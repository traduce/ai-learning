from openai import OpenAI, api_key
import os

def initialize_openai_client():
    
    #1. Initialize the OpenAI client
    api_key=os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("API key not found. Please set the OPENAI_API_KEY environment variable.")  


    client = OpenAI(api_key=api_key)

    print("OpenAI client initialized successfully.")
    
    return client   