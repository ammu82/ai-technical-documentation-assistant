
from sentence_transformers import SentenceTransformer

# Load the already downloaded model without internet
model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    local_files_only=True
)


def create_embeddings(texts):
    embeddings = model.encode(texts)
    return embeddings.tolist()
