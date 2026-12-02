
from app.services.vector_store import collection
from app.services.embedding_service import create_embeddings


def retrieve_chunks(query, top_k=3):

    print("Creating Query Embedding...")

    query_embedding = create_embeddings([query])

    print("Searching ChromaDB...")

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    documents = results.get("documents", [[]])[0]

    return documents


if __name__ == "__main__":

    question = "What are the experiments in Exercise 1?"

    results = retrieve_chunks(question, top_k=3)

    print("\nRelevant Chunks:")

    for i, chunk in enumerate(results, 1):
        print(f"\nChunk {i}:")
        print(chunk)


