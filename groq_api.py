import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Retrieve API key
api_key = os.getenv("GROQ_API_KEY")

# Groq API endpoint
url = "https://api.groq.com/openai/v1/chat/completions"

# Request headers
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# Request payload
payload = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {
            "role": "user",
            "content": "Explain APIs in simple terms."
        }
    ]
}

# Send request
response = requests.post(
    url,
    headers=headers,
    json=payload
)

# Extract AI response
if response.status_code == 200:
    data = response.json()
    answer = data["choices"][0]["message"]["content"]
    print("AI Response:", answer)
else:
    print("Error:", response.status_code, response.text)