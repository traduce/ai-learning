import chromadb

# Create an in-memory Chroma client
client = chromadb.Client()

# Create a collection
collection = client.create_collection("test_collection")

# Add documents
collection.add(
    documents=[
        "Python is a programming language",
        "ChromaDB is a vector database",
        "LangChain helps build RAG applications"
    ],
    ids=["1", "2", "3"]
)

# Query documents
results = collection.query(
    query_texts=["What is a vector database?"],
    n_results=2
)

print("Query Results:")
print(results)