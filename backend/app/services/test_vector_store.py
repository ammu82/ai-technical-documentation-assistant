from app.services.pdf_extractor import extract_pdf_text
from app.services.text_chunker import split_text
from app.services.embedding_service import create_embeddings
from app.services.vector_store import store_chunks

file_path = "data/uploads/JAVA LAB.pdf"

print("Reading PDF...")
text = extract_pdf_text(file_path)

print("Splitting Text...")
chunks = split_text(text)
print("Total Chunks:", len(chunks))

print("Creating Embeddings...")
embeddings = create_embeddings(chunks)

print("Storing in ChromaDB...")
total = store_chunks(chunks, embeddings, "JAVA LAB.pdf")

print("Total Chunks Stored:", total)
print("ChromaDB Storage Successful!")
