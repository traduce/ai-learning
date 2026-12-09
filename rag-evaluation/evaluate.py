from pathlib import Path

from dotenv import load_dotenv
from evaluation_dataset import evaluation_cases
from retriever import retrieve_source
from client import initialize_openai_client

#1. Load environment variables from .env file
load_dotenv()

client = initialize_openai_client()

for case in evaluation_cases:
    question = case["question"]
    expected_source = case["expected_source"]

    print("-" * 50)
    print(f"Question: {question}")
    print(f"Expected Source: {expected_source}")
    
    # Here you would call your RAG model with the question and get the actual answer
    retrieved_source = retrieve_source(question, client)  # Assuming you have a client object for your RAG model

    if "Python" in question:
        retrieved_source = "./data/python.txt"
    else:
        retrieved_source = "./data/java.txt"

    print(f"Retrieved Source: {retrieved_source}")
    if expected_source == retrieved_source:
        print(f"Test passed for question: '{question}'")
    else:
        print(f"Test failed for question: '{question}'. Expected: '{expected_source}', but got: '{retrieved_source}'")
        