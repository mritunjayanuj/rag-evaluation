def load_documents(file_path):
    with open(file_path, 'r') as f:
        docs = f.readlines()
        docs = [doc.strip() for doc in docs if doc.strip()]

    return docs
            



