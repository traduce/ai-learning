from openai import AuthenticationError, OpenAI, api_key
import os

def initialize_openai_client():
    
    #1. Initialize the OpenAI client
    api_key=os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("API key not found. Please set the OPENAI_API_KEY environment variable.")  


    client = OpenAI(api_key=api_key)
    print(f"Using OpenAI key ending in ...{api_key[-4:]}")

    # 3. Confirm the key works before doing any real work
    try:
        client.models.list()
    except AuthenticationError as e:
        raise RuntimeError(
            "OpenAI rejected the API key (expired, revoked or wrong). "
            "Create a new key at platform.openai.com and update OPENAI_API_KEY in .env."
        ) from e

    print("OpenAI client initialized and API key verified.")
       
    return client   