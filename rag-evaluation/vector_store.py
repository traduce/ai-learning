import chromadb

def get_chroma_client():
    return chromadb.PersistentClient(path="./chroma_db")

def create_vector_store(chunks,reset_collection=True):
    # Create a Chroma client
    chroma_client = get_chroma_client()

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

def search_vector_store(query_embedding, top_k,where_clause=None):
    # Create a Chroma client
    chroma_client = get_chroma_client()

    # Get the collection
    collection = chroma_client.get_collection(name="rag_knowledge_base")

    # Perform a similarity search
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results

def get_collection():
    # Get the collection
    chromadb_client = get_chroma_client()
    collection = chromadb_client.get_collection(name="rag_knowledge_base")
    
    return collection