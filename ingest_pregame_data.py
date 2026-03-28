import os

def load_txt_files(folder_path):
    #Loads all .txt files from a folder and stores their filename and text content
    documents = []
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
            documents.append({
                "source": filename,
                "text": text
            })
    return documents

def simple_chunk_text(text, chunk_size=400, overlap=50):
    #Splits a long string into smaller overlapping chunks so they are easier to process
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def chunk_documents(documents):
    #Takes each document and breaks it into chunks while keeping track of the source file
    chunked_data = []
    for doc in documents:
        text = doc["text"]
        source = doc["source"]
        chunks = simple_chunk_text(text)
        for i, chunk in enumerate(chunks):
            chunked_data.append({
                "text": chunk,
                "source": source,
                "chunk_id": i
            })
    return chunked_data

if __name__ == "__main__":
    #Load documents
    base_dir = os.path.dirname(os.path.abspath(__file__))
    folder_directory = os.path.join(base_dir, "PregameStandupNotes")
    docs = load_txt_files(folder_directory)
    print(f"Loaded {len(docs)} documents")
    #Chunk documents
    chunked_docs = chunk_documents(docs)
    print(f"Total chunks created: {len(chunked_docs)}")