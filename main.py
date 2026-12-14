import os
from dotenv import load_dotenv
from groq_client import GroqClient
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = GroqClient(api_key)

first_answer = client.chat_completion("Explain AI in simple terms.")
second_answer = client.chat_completion("Explain Machine Learning in simple terms.")

print("first Answer:", first_answer)
print("Second Answer:", second_answer)