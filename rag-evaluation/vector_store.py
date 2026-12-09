import chromadb

def create_vector_store(chunks,reset_collection=True):
    # Create a Chroma client
    chroma_client = chromadb.PersistentClient(path="./chroma_db")

    if reset_collection:
        # Delete the existing collection if it exists
        try:
            chroma_client.delete_collection("rag_knowledge_base")
            print("Existing collection 'rag_knowledge_base' deleted.")
        except Exception as e:
            print(f"No existing collection to delete: {e}")
            pass

    # Create a collection for storing embeddings
    collection = chroma_client.get_or_create_collection(name="rag_knowledge_base",metadata={"hnsw:space": "cosine"})

    ids = []
    documents = []
    metadatas = []
    embeddings = []

    for chunk in chunks:
        # Create embeddings for each chunk
        ids.append(f"{chunk['source']} -chunk-{chunk['chunk_id']}")
        documents.append(chunk['text'])
        embeddings.append(chunk['embedding'])
        metadatas.append({"source": chunk['source'], "chunk_id": chunk['chunk_id']})    
    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )
    return collection