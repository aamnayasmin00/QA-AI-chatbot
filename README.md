# QA-AI-chatbot
This FastAPI-based QA Assistant integrates OpenAI to generate structured automation scripts and test strategies. It features Pydantic validation, CORS support for cross-origin requests, and serves a built-in UI from a static directory. Secure credential management is handled via python-dotenv for professional QA workflows
AI-Powered QA Automation Bot

An intelligent, full-stack web application designed to assist QA engineers in generating automation blocks, test strategies, and technical documentation using OpenAI's specialized models.

## 🚀 Features
- **FastAPI Backend**: High-performance, asynchronous API handling.
- **AI Integration**: Custom system prompting to ensure responses are formatted as specialized QA blocks.
- **Environment Management**: Secure API key handling via `.env` files.
- **Static Hosting**: Automatically serves frontend assets from the `/static` directory.

## 🛠️ Prerequisites
- Python 3.9+
- OpenAI API Key

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd qa-bot-project
Install dependencies:

Bash
pip install fastapi openai python-dotenv pydantic uvicorn
Configure Environment:
Create a .env file in the root directory:

Code snippet
OPENAI_API_KEY=your_actual_api_key_here
🚦 Getting Started
Start the server:

Bash
uvicorn qa_bot:app --reload
Access the Application:

Web Interface: http://localhost:8000/

API Documentation (Swagger): http://localhost:8000/docs

🔌 API Endpoints
POST /ask
Submit a technical query to receive an AI-generated QA response.

Payload: {"message": "How do I automate a login popup in Selenium?"}

Response: JSON object containing structured QA automation blocks.

📂 Project Structure
qa_bot.py: Main application logic and API routes.

.env: Secret configuration (not to be committed).

static/: Directory containing HTML, CSS, and JS files.
