import os
import warnings
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
warnings.filterwarnings("ignore")
import faiss
from transformers.utils import logging
logging.set_verbosity_error()
import numpy as np
from ingest_pregame_data import load_txt_files, chunk_documents
from ingest_stats_table_data import load_csv_files, chunk_csv_data
from build_similarity_search_index import build_faiss_index, search, load_index

def simple_summary(chunks):
    # Creates a simple summary by truncating and listing the retrieved chunks
    summary = "Summary of retrieved context:\n"
    for i, chunk in enumerate(chunks):
        # Turns text into a single line and truncates to 150 characters for a concise summary
        cleaned = chunk.replace("\n", " ").strip()
        summary += str(i+1) + ") " + cleaned[:150] + "...\n"
    return summary

def main():
    print("Loading data...")
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    folder_directory = os.path.join(BASE_DIR, "PregameStandupNotes")
    csv_path = os.path.join(BASE_DIR, "StatsTableData", "StatsTableData.csv")
    # Load pregame notes data
    docs = load_txt_files(folder_directory)
    pregame_chunks = chunk_documents(docs)
    # Load CSV data
    df = load_csv_files(csv_path)
    stats_chunks = chunk_csv_data(df)
    # Combine all chunks
    chunked_docs = pregame_chunks + stats_chunks
    # File paths used to save and reuse the FAISS index and stored chunks instead of rebuilding each run
    index_path = "faiss.index"
    chunks_path = "chunks.npy"
    # Load or build index
    if os.path.exists(index_path) and os.path.exists(chunks_path):
        print("Loading cached FAISS index...")
        index = load_index(index_path)
        chunked_docs = np.load(chunks_path, allow_pickle=True).tolist()
    else:
        print("Building FAISS index from scratch...")
        index, _ = build_faiss_index(chunked_docs)
        faiss.write_index(index, index_path)
        np.save(chunks_path, np.array(chunked_docs, dtype=object))
    # Input a query to search against the indexed chunks
    query = input("\nEnter your query: ")
    # Retrieve top-k results (most similar chunks) from the FAISS index based on the query embedding
    results = search(query, index, chunked_docs, k=5)
    if not results:
        print("\nNo relevant context found.")
        return
    # Remove repeated or duplicate chunks from the search results to ensure the output is concise and non-redundant
    seen = set()
    unique_results = []
    for r in results:
        text_obj = r["text"]
        text = text_obj["text"]
        if text not in seen:
            unique_results.append(r)
            seen.add(text)
    # Output: print retrieved chunks with scores, then generate a simple summary of the context
    print("\n--- Top Retrieved Evidence ---\n")
    # i is the index, r is the actual dictionary containing the chunk and score
    for i, r in enumerate(unique_results):
        score = r.get("score", None)
        print(f"[Rank {i+1}]")
        if score is not None:
            print(f"Score: {score:.4f}\n")
        text = r["text"]["text"]
        source = r["text"].get("source", "unknown")
        # Add a label to indicate the source of the retrieved chunk (CSV stats table vs pregame notes) for better printed context
        if source == "stats_table":
            source_label = "[Source: CSV Stats Table]"
        else:
            source_label = f"[Source: Notes - {source}]"
        print(source_label)
        # Remove empty lines from the retrieved chunk for cleaner output
        clean_text = "\n".join([line for line in text.split("\n") if line.strip() != ""])
        print(clean_text)
        print("-" * 80)
    # Print the summary
    retrieved_chunks = [r["text"]["text"] for r in unique_results]
    print("\n--- Summary ---\n")
    print(simple_summary(retrieved_chunks))

if __name__ == "__main__":
    main()