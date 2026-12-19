import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen2.5:3b",
        "prompt": "Explain NLP in one sentence.",
        "stream": False,
        "options": {
            "num_gpu": 0,
            "num_ctx": 2048,
            "num_thread": 4
        }
    },
    timeout=600
)

print("Status:", response.status_code)
print("Response:", response.text)