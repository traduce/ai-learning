def create_embedding(embedding_client,text):
    response = embedding_client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return [item.embedding for item in response.data]