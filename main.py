from src.chunker import create_chunks
from src.loader import load_documents
from src.embedder import get_embedding
from src.vector_store import VectorStore


def main():
    docs = load_documents('data/documents.txt')
    chunks = create_chunks(docs, chunk_size=5)
    
    store = VectorStore()

    for chunk in chunks:
        emb = get_embedding(chunk['text'])
        store.add(emb, chunk)

    print('Index built')

    test_query = "What is diabetes?"

    query_emb = get_embedding(test_query)

    result = store.search(query_emb, top_k=3)

    print('=========== Retrieval Result =============')
    for r in result:
        print(r)


if __name__ == '__main__':
    main()