import chromadb
import uuid

client = chromadb.Client()
collection = client.get_or_create_collection("rag_db")

def store_embeddings(chunks, embeddings):
    for chunk, embedding in zip(chunks, embeddings):
        collection.add(
            documents=[chunk],
            embeddings=[embedding.tolist()],
            ids=[str(uuid.uuid4())]
        )

def query_db(query_embedding):
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=3
    )
    return results