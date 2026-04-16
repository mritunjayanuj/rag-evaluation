def chunk_text(text: str, chunk_size: int=8):
    words = text.split()
    chunks: list[str] = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    
    return chunks


def create_chunks(docs, chunk_size:int = 8):

    all_chunks = []

    for doc_id, doc in enumerate(docs):
        chunks = chunk_text(doc, chunk_size)

        for chunk_id, chunk in enumerate(chunks):
            all_chunks.append({
                'doc_id': doc_id,
                'chunk_id': chunk_id,
                'text': chunk
            })

    return all_chunks