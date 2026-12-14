from csv import excel

import requests


class GroqClient:
    """A client for communicating with Groq's API."""

    def __init__(self, api_key):
        if not api_key:
            raise ValueError("API key is missing")

        self.api_key = api_key
        self.url = "https://api.groq.com/openai/v1/chat/completions"

    def chat_completion(self, message):
        """Send a message to Groq and return the AI response."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "openai/gpt-oss-120b",
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        }
        try:
            response = requests.post(
            self.url,
            headers=headers,
            json=payload,
            timeout=30
        )

        except requests.exceptions.RequestException as error:
            return f"Request failed:{error}"

        if response.status_code == 200:
            data = response.json()
            answer = data["choices"][0]["message"]["content"]
            return answer
        else:
            return f"error:{response.status_code}-{response.text}"