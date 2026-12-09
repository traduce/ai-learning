import os

from openai import OpenAI, api_key
from dotenv import load_dotenv
from chunker import create_chunks
from embedding import create_embedding
from vector_store import create_vector_store
from client import initialize_openai_client
from document_loader import load_text_from_file

#1. Load environment variables from .env file
load_dotenv()

#2. Initialize the OpenAI client
client = initialize_openai_client()

#3. Load Document
java_file_path = os.getenv("LOAD_TEXT_FILE_PATH_JAVA")
python_file_path = os.getenv("LOAD_TEXT_FILE_PATH_PYTHON")


#4. Load Document
java_text = load_text_from_file(java_file_path)
python_text = load_text_from_file(python_file_path)

#5. Chunk Document
chunk_size = 50  # Number of words per chunk
overlap = 10      # Number of overlapping words between chunks
java_chunks = create_chunks(java_text, "Java", chunk_size, overlap)
python_chunks = create_chunks(python_text, "Python", chunk_size, overlap)



total_chunks = java_chunks + python_chunks

print(f"Total chunks created: {len(total_chunks)}")

#6. Create Embeddings
texts = [chunk['text'] for chunk in total_chunks]
embeddings = create_embedding(client, texts)

#7. Associate embeddings with chunks
for chunk, embedding in zip(total_chunks, embeddings):
    chunk['embedding'] = embedding

print("Embeddings created and associated with chunks successfully.")

#8. Save or return the chunks with embeddings for further processing (e.g., storing in a vector store)
collection = create_vector_store(total_chunks, reset_collection=True)
print("Vector store created and populated successfully.")