
import httpx


def ask_llm(prompt: str) -> str:
    url = "http://127.0.0.1:11434/api/chat"

    payload = {
        "model": "qwen2.5:3b",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    }

    response = httpx.post(
        url,
        json=payload,
        timeout=120,
        trust_env=False
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]
