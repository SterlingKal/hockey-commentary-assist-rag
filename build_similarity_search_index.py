import faiss
import numpy as np
from create_embeddings import create_embeddings, get_embedding
import os

def build_faiss_index(chunked_docs):
    # Builds a Facebook AI Similarity Search (FAISS) index from document chunk embeddings
    # FAISS index: a searchable collection of embeddings used for similarity search
    embeddings = create_embeddings(chunked_docs)
    dimension = embeddings.shape[1]
    # Creates a FAISS index that uses L2 (Euclidean) distance to compare and search embeddings
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index, embeddings

def search(query, index, chunked_docs, k=3):
    # Searches the FAISS index for the most similar document chunks to the query
    # Turn the query into an embedding
    query_embedding = get_embedding(f"query: {query}")
    # Format the embedding for FAISS
    query_embedding = np.array([query_embedding]).astype("float32")
    # Search the FAISS index for the top k most similar embeddings to the query embedding
    distances, indices = index.search(query_embedding, k)
    # Retrieve the actual chunks corresponding to the top k indices
    results = []
    for dist, idx in zip(distances[0], indices[0]):
        results.append({
            "text": chunked_docs[idx],
            "score": float(1 / (1 + dist))  # L2 distance but converted to similarity score (higher is more similar)
        })
    return results

def save_index(index, path):
    # Saves the FAISS index to disk so it doesn’t need to be rebuilt every run
    faiss.write_index(index, path)

def load_index(path):
    # Loads a saved FAISS index from disk for faster startup
    return faiss.read_index(path)