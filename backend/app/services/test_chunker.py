from app.services.pdf_extractor import extract_pdf_text
from app.services.text_chunker import split_text

file_path = "data/uploads/JAVA LAB.pdf"

text = extract_pdf_text(file_path)
chunks = split_text(text)

print("Total Chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print(chunk)
