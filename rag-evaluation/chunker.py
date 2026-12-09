def create_chunks(text,source,chunk_size,overlap):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")
    if overlap < 0:
        raise ValueError("overlap must be greater than or equal to 0")
    if overlap >= chunk_size:
        raise ValueError("overlap must be less than chunk_size")

    words = text.split()
    chunks = [] 
    chunk_id = 0
    step = chunk_size - overlap
    for i in range(0, len(words), step):
        end = i + chunk_size
        chunk_text = " ".join(words[i:end])
        chunks.append({"chunk_id": chunk_id, "text": chunk_text, "source": source})
        chunk_id += 1
        if end >= len(words):
            break
    return chunks