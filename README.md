Simple AI Agent 🤖

A Python practice project from the ATF AI School, demonstrating Groq API integration, object-oriented programming (OOP), and basic API communication.

 Project Overview

Simple AI Agent is a Python application that connects to the Groq API to generate AI-powered responses from user prompts.

The project uses a reusable "GroqClient" class to manage API communication, making the code easier to organize, understand, and maintain.

 Features

- Groq API integration.
- Reusable Python client class.
- Object-oriented programming.
- Secure API key management using environment variables.
- Error handling for failed requests.
- Multiple API requests using one client instance.

 Technologies Used

- Python 3
- Groq API
- Requests
- Python-dotenv
- Git and GitHub
- PyCharm

 Project Structure

simple-ai-agent/
│
├── groq_api.py
├── groq_client.py
├── main.py
├── requirement.txt
├── .env.example
├── .gitignore
└── README.md

 Installation and Setup

1. Clone the repository

git clone https://github.com/AHMAD-GAMBAKI/simple-ai-agent.git

2. Navigate into the project directory

cd simple-ai-agent

3. Create a virtual environment

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

4. Install dependencies

python -m pip install -r requirement.txt

5. Configure your API key

Create a ".env" file in the project root directory and add:

GROQ_API_KEY=your_groq_api_key_here

Replace the placeholder with your own Groq API key.

Important: Never upload your actual ".env" file or API key to GitHub.

6. Run the application

python main.py

 What I Learned

Through this project, I practised:

- Python classes and objects.
- Constructors and the "self" parameter.
- Encapsulation and abstraction.
- Making HTTP POST requests.
- Working with JSON responses.
- Environment variables and API key security.
- Exception handling.
- Git version control and GitHub.

 Project Goal

This project is part of my journey toward becoming an AI Engineer. It represents my practical application of Python programming, API integration, and object-oriented programming.

 Author

Ahmad Ibrahim Umar

GitHub: "AHMAD-GAMBAKI" (https://github.com/AHMAD-GAMBAKI)

Project: "Simple AI Agent" (https://github.com/AHMAD-GAMBAKI/simple-ai-agent)