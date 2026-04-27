import os
import urllib.request
import json

def ask_llm(query: str, context: str) -> str:
    api_key = os.environ.get("GROQ_API_KEY")
    prompt = f"""You are a financial portfolio assistant. Use ONLY the data below to answer the question.
Be concise and specific. Include relevant numbers from the data.

DATA:
{context}

QUESTION: {query}

ANSWER:"""

    url = "https://api.groq.com/openai/v1/chat/completions"
    body = json.dumps({
        "model": "llama3-8b-8192",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 512
    }).encode()

    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    })
    with urllib.request.urlopen(req) as r:
        data = json.loads(r.read())
    return data["choices"][0]["message"]["content"].strip()