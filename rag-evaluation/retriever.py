import chromadb
from dotenv import load_dotenv
from embedding import create_embedding

def retrieve_source(question,client):
    # Create a Chroma client
    chroma_client = chromadb.PersistentClient(path="./chroma_db")    

    # Query the vector store for the most similar chunk
    collection = chroma_client.get_collection("rag_knowledge_base")
    
    # query_embedding .query(
    #     query_embeddings=[question_embedding],
    #     n_results=1
    # )

    # Create an embedding for the question
    question_embedding = create_embedding(client, [question])[0]

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=1
    )

    source = results['metadatas'][0][0]['source'] 

    if source:
        return source
    else: 
        return None
