from app.services.embedding_service import create_embeddings

texts = [
    "Java is a programming language",
    "Python is used for AI"
]

embeddings = create_embeddings(texts)

print("Total Embeddings:", len(embeddings))
print("Vector Size:", len(embeddings[0]))
print("Embedding Created Successfully")