from vector_store import get_collection

# Load the collection from the vector store
collection = get_collection()

question = input("Ask a question: ")

results = collection.query(
    query_texts=[question],n_results=5)

print("Top 5 results:")
for i, result in enumerate(results['documents'][0],start=1):
    print(f"---Chunk---: {i} :DOC:   {result}")
    print()
    