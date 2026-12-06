
import os
import requests

def ask_zeno(question):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "ZENO: AI API key is not configured."

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "You are ZENO, a friendly personal AI assistant. Reply in the user's language, including Hindi and English."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]

    except requests.RequestException:
        return "ZENO: I could not connect to AI right now."

if __name__ == "__main__":
    question = input("You: ")
    print("ZENO:", ask_zeno(question))
  
