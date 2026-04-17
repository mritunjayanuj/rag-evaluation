import requests
def build_prompt(query, contexts):

    context_text = "\n".join(contexts)
    prompt = f"""
        You are a helpful assistant.
        Use ONLY the context below to answer the question.
        If the answer is not in the context, JUST SAY "I don't know" NOTHING ELSE.

        Context:
        {context_text}

        Question:
        {query}

        Answer: """
    return prompt

def call_llm(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )
    
    return response.json()["response"]