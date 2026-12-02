
from app.services.pdf_extractor import extract_pdf_text

file_path = "data/uploads/JAVA LAB.pdf"

text = extract_pdf_text(file_path)

print("PDF TEXT:")
print(text[:2000])
