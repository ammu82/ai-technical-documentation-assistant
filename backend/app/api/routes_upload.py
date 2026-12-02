

from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from pydantic import BaseModel

from app.services.pdf_extractor import extract_pdf_text
from app.services.text_chunker import split_text
from app.services.embedding_service import create_embeddings
from app.services.vector_store import store_chunks
from app.services.rag_pipeline import ask_question

router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


class QuestionRequest(BaseModel):
    question: str
    language: str = "English"


@router.post("/upload")
async def upload_documents(files: list[UploadFile] = File(...)):
    uploaded_files = []

    for file in files:
        if not file.filename or not file.filename.lower().endswith((".pdf", ".txt")):
            continue

        file_path = UPLOAD_DIR / Path(file.filename).name
        content = await file.read()
        file_path.write_bytes(content)

        try:
            if file_path.suffix.lower() == ".pdf":
                text = extract_pdf_text(str(file_path))
            else:
                text = content.decode("utf-8")

            chunks = split_text(text)

            if not chunks:
                uploaded_files.append({
                    "filename": file_path.name,
                    "error": "No readable text found"
                })
                continue

            embeddings = create_embeddings(chunks)
            total = store_chunks(chunks, embeddings, file_path.name)

            uploaded_files.append({
                "filename": file_path.name,
                "total_chunks": total
            })

        except Exception as e:
            uploaded_files.append({
                "filename": file.filename,
                "error": str(e)
            })

    return {
        "message": "Document processing completed",
        "files": uploaded_files
    }


@router.post("/ask")
def ask_document_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a question"
        )

    supported_languages = [
        "English",
        "Telugu",
        "Hindi",
        "Tamil",
        "Kannada",
        "Malayalam"
    ]

    if request.language not in supported_languages:
        raise HTTPException(
            status_code=400,
            detail="Unsupported language"
        )

    try:
        answer = ask_question(
            request.question,
            request.language
        )

        return {
            "question": request.question,
            "language": request.language,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

