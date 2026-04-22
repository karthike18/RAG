from sentence_transformers import SentenceTransformer
from src.vectorstore.db import query_db

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_chunks(query):
    query_embedding = model.encode([query]).tolist()
    results = query_db(query_embedding)

    return results["documents"][0]