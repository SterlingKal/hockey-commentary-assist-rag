import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
# SentenceTransformer converts text into embeddings for similarity search
# "all-MiniLM-L6-v2" is a fast, lightweight model that produces good quality embeddings
model = SentenceTransformer('all-MiniLM-L6-v2')

def create_embeddings(chunked_docs):
    # Takes a list of chunks (dictionaries) and returns embeddings
    texts = [doc["text"] for doc in chunked_docs]
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=False
    )
    return embeddings.astype("float32")

def get_embedding(text):
    # Embeds a single query string
    embedding = model.encode(text, convert_to_numpy=True)
    return embedding.astype("float32")
