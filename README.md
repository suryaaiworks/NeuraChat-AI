# NeuraChat AI

> **"Your Private AI Assistant powered by Local LLMs."**

NeuraChat AI is a modern, high-performance, and entirely offline conversational AI assistant built with **Python**, **Streamlit**, and **Ollama**. Running locally on your own machine, it guarantees 100% data privacy, zero API costs, and offline capability.

## 📱 Interface Preview

![NeuraChat AI interface mockup](assets/neurachat_ui_preview.png)

---

## 📖 Overview

NeuraChat AI transforms local language models into a premium, ChatGPT-like productivity hub. It is engineered with a modular directory structure, modern UI patterns, and core tools to make your locally running LLMs accessible, fast, and secure.

---

## ✨ Features

- **🔒 100% Privacy & Data Ownership**: No chats leave your local machine.
- **🤖 Automatic Model Detection**: Dynamically queries your local Ollama instance and loads available models (e.g. `llama3.2`, `mistral`, `gemma2`, `qwen2.5`).
- **💬 Multi-Session Chat History**: Easily create, rename, switch, and delete chat conversations.
- **⚡ Real-Time Response Streaming**: Watch response chunks render dynamically as they are generated.
- **⏳ Typing Indicator**: Real-time visual feedback indicating when the model is processing/thinking.
- **📋 Copy Response Button**: Copy model responses to your clipboard instantly (client-side script, zero page reloads).
- **📝 Markdown & Code Highlighting**: Beautiful rendering of markdown formatting, including syntax highlighting for code blocks.
- **📈 Token & Word Counters**: Displays real-time stats (word count, estimated tokens) for assistant responses.
- **🕒 Message Timestamps**: Chronological records for all messages.
- **📥 Download Chat History**: Export full chat transcripts as formatted `.txt` files.
- **🎛️ Parameters Tuning**: Live sliders for creativity controls (Temperature) and custom System Prompt definitions.
- **🎨 Premium Dark Theme**: Minimalist interface featuring smooth gradients, rounded cards, and responsive sidebar layouts.

---

## 🏗️ Architecture

```mermaid
graph TD
    User([👤 User]) -->|Sends Prompt| App[💻 NeuraChat AI Streamlit App]
    App -->|Requests Stream| Client[⚙️ Ollama Local client API]
    Client -->|Local Socket| Daemon[🐳 Ollama Server Daemon]
    Daemon -->|Inference| LLM[🧠 Local LLM e.g., Llama 3.2]
    LLM -->|Stream Tokens| Daemon
    Daemon -->|JSON Chunks| Client
    Client -->|Text Stream| App
    App -->|Dynamic UI Render| User
```

---

## 🛠️ Tech Stack

- **Frontend/App framework**: [Streamlit](https://streamlit.io/) (v1.36.0+)
- **HTTP Client**: [Requests](https://requests.readthedocs.io/)
- **Backend Model Runner**: [Ollama](https://ollama.com/)
- **Styling**: Custom CSS and HTML injection for high-fidelity dark themes
- **Core language**: Python (v3.8+)

---

## 📂 Project Structure

```text
NeuraChat-AI/
│
├── .streamlit/
│   └── config.toml          # Base Streamlit configuration (Theme & Colors)
│
├── components/
│   ├── __init__.py
│   ├── custom_css.py        # Custom dark theme and typing animation stylesheets
│   ├── sidebar.py           # Sidebar layout (logo, selectbox, sliders, actions)
│   └── chat_area.py         # Chat feed, metadata footer, copy scripts, and downloads
│
├── utils/
│   ├── __init__.py
│   ├── chat_manager.py      # Conversation histories, word counter, and transcript compiler
│   └── ollama_client.py     # Ollama API client handlers (check health, fetch models, stream chat)
│
├── app.py                   # App entrypoint (main workflow coordinator)
├── requirements.txt         # Package requirements
├── README.md                # Project documentation
└── .gitignore               # Ignored files (virtual envs, local caches, secrets)
```

---

## 🚀 Installation & Setup

### Step 1: Install Ollama
Download and install the appropriate package for your system from the official website:
👉 **[ollama.com/download](https://ollama.com/download)**

Verify the installation is successful by running:
```bash
ollama --version
```

### Step 2: Download a Model
Pull one or more models you'd like to use. For a balance of speed and quality, we recommend:
```bash
ollama pull llama3.2
```
For other options:
```bash
ollama pull gemma2:2b       # Highly capable small model
ollama pull qwen2.5:3b      # Outstanding multilingual performance
ollama pull mistral         # Reliable 7B parameter base model
```

### Step 3: Clone & Setup the Environment
Clone this project directory, enter the folder, and create a virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run NeuraChat AI
Make sure the Ollama app is running in the background, then run:
```bash
streamlit run app.py
```
Open the provided URL (usually `http://localhost:8501`) in your browser to start chatting!

---

## 🔮 Future Ready Roadmap

NeuraChat AI is designed with modular layers (separate UI and utility scopes) so you can easily implement the following:
- **🗂️ RAG (Retrieval-Augmented Generation)**: Ingest local documents (PDF, Markdown, TXT) and ground chat responses in their content.
- **🎙️ Voice Assistant**: Speech-to-text (Whisper) and text-to-speech (TTS) interfaces for hand-free conversation.
- **🎨 Image Understanding**: Feed visual content to multimodal local models like `llava` or `bakllava`.
- **🌐 Web Search**: Integrate DuckDuckGo or Tavily local APIs to enrich responses with live internet summaries.
- **🔌 MCP Integration**: Support Model Context Protocol to give local models capabilities to execute tasks on your filesystem, databases, and IDE tools safely.

---

## 📄 License

This project is licensed under the MIT License. Feel free to modify, distribute, and build upon it.
