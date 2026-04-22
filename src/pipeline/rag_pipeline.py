from src.retrieval.retriever import retrieve_chunks
from src.llm.gemini import generate_response

def rag_pipeline(query):
    chunks = retrieve_chunks(query)
    context = "\n".join(chunks)

    response = generate_response(context, query)

    return response, chunks