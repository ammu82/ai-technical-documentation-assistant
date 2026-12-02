
import chromadb
from chromadb.config import Settings

# Create ChromaDB client
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Create or get collection
collection = client.get_or_create_collection(
    name="technical_documents"
)

def store_chunks(chunks, embeddings, filename):
    if not chunks:
        print("No chunks found!")
        return 0

    ids = [
        f"{filename}_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {"source": filename, "chunk": i}
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)
