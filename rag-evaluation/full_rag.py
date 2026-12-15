from client import initialize_openai_client
from vector_store import get_collection
from embedding import create_embedding
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# Initialize the OpenAI client
client = initialize_openai_client()

# Load the collection from the vector store
collection = get_collection()

# Ask a question
question = input("Ask a question: ")

# Create an embedding for the question
question_embedding = create_embedding(client, [question])[0]


# Retrieve the top 3 results from the vector store based on the question
results = collection.query(
    query_embeddings=[question_embedding],
    n_results=3
)

print("\nDEBUG RETRIEVAL")
print("=" * 60)

for i in range(len(results["documents"][0])):
    print(f"\nResult #{i+1}")

    print("\nDistance:")
    print(results["distances"][0][i])

    print("\nMetadata:")
    print(results["metadatas"][0][i])

    print("\nDocument:")
    print(results["documents"][0][i])

    print("\n" + "-" * 60)

documents = results['documents'][0]
metadatas = results['metadatas'][0]

# Safety check to ensure that documents and metadatas are not empty
if not documents or not metadatas:
    print("No results found for the given question.")
    exit(1)

# Build context from the retrieved chunks
context = "\n\n".join(documents)
                      
print("Top 3 results:")
print("="*60)
print(context)
print("="*60)

# Create prompt for the LLM with the context and the question
prompt = f"""
Answer the questioin using only the context below. 
Context: {context}

Question: {question}
If the answer is not contained within the context, say:
 "I don't know".


"""

# Call OPenAI API to get the answer
response = client.chat.completions.create(
    model="gpt-4o-mini",    
    messages=[
        {"role": "user", "content": prompt}
    ]
)

answer = response.choices[0].message.content.strip()
print("\nAnswer:")
print("="*60)
print(answer)

print(f"Tokens used: prompt={response.usage.prompt_tokens},"
       f" answer=: {response.usage.completion_tokens},"
     f" total: {response.usage.total_tokens}")


print("\nSource of the answer:")
print("="*60)

#Display the sources of the retrieved chunks
sources = set()
for metadata in metadatas:
    source = metadata.get('source', 'Unknown source')
    sources.add(source) 

for source in sources:
    print(source)