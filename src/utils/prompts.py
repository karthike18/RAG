def build_prompt(context, query):
    return f"""
You are an intelligent AI assistant.

Context from PDF:
{context}

User Question:
{query}

Instructions:
- Use PDF context primarily
- If not enough, use external knowledge
- Mention clearly if using external knowledge
- Give clear and concise answer
"""