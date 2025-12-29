# retriever.py (contoh)
def retrieve(query, top_k=5):
    results = collection.query(query_texts=[query], n_results=top_k)
    # results.documents, results.distances, results.metadatas
    return results
