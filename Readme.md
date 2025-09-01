⚡ Agentic AI with LangGraph + FastAPI + Streamlit

This project is an experimental application for building agentic AI systems using LangGraph and serving them with FastAPI, paired with a Streamlit frontend for user interaction.

The app lets you:

Define your own AI agent’s system prompt.

Choose from available Groq or OpenAI models.

Enable or disable a search tool for external knowledge.

Interact with the agent through a simple, browser-based frontend.

🚀 Features

Frontend built with Streamlit.

Backend powered by FastAPI (served with Uvicorn).

Multiple model providers supported (Groq, OpenAI).

Extendable to support tools like search or custom APIs.

🛠️ Installation

Clone the repo and install dependencies with Pipenv:

# Clone repository
git clone https://github.com/your-username/agentic-ai-app.git
cd agentic-ai-app

# Install dependencies
pip install pipenv
pipenv install

# Activate environment
pipenv shell

▶️ Running the Project

You need to run both backend (FastAPI) and frontend (Streamlit).

1️⃣ Start the Backend (FastAPI with Uvicorn)
uvicorn backend:app --reload --host 0.0.0.0 --port 8000


The API will be available at:
👉 http://127.0.0.1:8000

Interactive docs:
👉 http://127.0.0.1:8000/docs

2️⃣ Start the Frontend (Streamlit)
streamlit run frontend.py --server.port 8501 --server.address 0.0.0.0


The frontend will open in your browser at:
👉 http://localhost:8501

📂 Project Structure
Agentic-AI-App/
│── backend.py       # FastAPI backend (API endpoints, LangGraph logic)
│── frontend.py      # Streamlit frontend (UI for interaction)
│── Pipfile          # Pipenv dependencies
│── Pipfile.lock
│── README.md        # Documentation

⚡ Example Workflow

Start the backend:

uvicorn backend:app --reload --host 0.0.0.0 --port 8000


Start the frontend:

streamlit run frontend.py --server.port 8501 --server.address 0.0.0.0


Define your agent’s system prompt (e.g., "You are a helpful AI that explains concepts clearly.").

Select a model provider (Groq, OpenAI).

Ask the agent your question from the frontend.

🔑 Environment Variables

Create a .env file in the root directory and add your API keys:

# .env file
OPENAI_API_KEY=your_openai_api_key_here
GROQ_API_KEY=your_groq_api_key_here

🧩 Next Steps

Implement LangGraph flows in the backend.

Connect frontend inputs with backend responses.

Add more tools (search, math, API integrations).

📜 License

This project is licensed under the MIT License.