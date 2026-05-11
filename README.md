# Flask Ollama Chatbot

A simple AI chatbot built using Flask and Ollama.

This application allows users to chat with a local AI model running through Ollama without requiring external APIs.

---

# Features

- Local AI Chatbot
- Flask Backend
- Ollama Integration
- Mistral AI Model
- Offline AI Responses
- Simple Chat Interface
- No OpenAI API Required

---

# Technologies Used

- Python
- Flask
- Ollama
- Mistral AI
- HTML/CSS

---

# How It Works

1. User enters a message
2. Flask sends the message to Ollama
3. Ollama processes the request using the Mistral model
4. AI-generated response is returned to the user

---

# Architecture

```text
User Message
      ↓
Flask Backend
      ↓
Ollama API
      ↓
Mistral AI Model
      ↓
AI Response
```

---

# Installation

## Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

## Open Project

```bash
cd flask-ollama-chatbot
```

## Create Virtual Environment

```bash
python3 -m venv venv
```

## Activate Virtual Environment

### Mac/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download Ollama:

https://ollama.com/download

Pull Mistral Model:

```bash
ollama pull mistral
```

Run Ollama:

```bash
ollama run mistral
```

---

# Run Application

```bash
python3 app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

# Future Improvements

- Better UI
- Chat History
- Streaming Responses
- Multiple AI Models
- User Authentication
- Voice Input
- Markdown Rendering

---

# Concepts Demonstrated

- Flask Web Development
- Local LLM Integration
- AI Chatbot Development
- Ollama Usage
- Offline AI Applications

---

# Author

Ashish Sajeev
