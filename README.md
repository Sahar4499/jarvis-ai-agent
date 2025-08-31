# 🤖 LangAgent – Jarvis AI Assistant

**Jarvis** is a smart, modular AI assistant built with **LangGraph**, **LangChain**, and **Ollama** (TinyLLaMA).  
It features built-in tools, a graphical user interface (GUI), and a routing system that decides whether to use an LLM or a specialized tool.

---

## ✨ Features

- 🔀 **Routing Agent** (LLM ↔️ Tools)
- 🧠 **LLM via Ollama** (`tinyllama`) — fully local
- 💬 Friendly assistant persona ("Jarvis")
- 🖥️ **GUI interface** with custom background
- 📁 Read `.txt` / `.md` files
- 📲 Send Telegram messages (Bot API)
- 📬 Send emails via Gmail (App Password)
- 🌦 Get live weather info (via [wttr.in](https://wttr.in))
- 🧩 Easily extendable tool-based system

---

## 📁 Project Structure
lang_agent/
│
├── assistant_graph.py       # LangGraph logic for agent routing
├── main.py                  # GUI app runner (Jarvis)
├── run_all.sh               # Terminal script to launch everything
│
├── tools/                   # All functional tools
│   ├── file_tool.py
│   ├── telegram_tool.py
│   ├── email_tool.py
│   └── weather_tool.py
│
├── secrets.py               # Gmail app password credentials (local)
├── agent-credentials.json   # (optional) service account file
├── background.png           # GUI background image for Jarvis
├── pyproject.toml
├── README.md
└── venv/                    # Virtual environment (ignored by Git)

---

## 🧪 Requirements

- Python 3.10+ recommended
- [Ollama](https://ollama.com) installed and running locally
- Gmail App Password (for email tool)
- Telegram Bot Token (for Telegram tool)

---

## 🚀 Usage

```bash
# Activate virtualenv
source venv/bin/activate

# Run Jarvis Assistant GUI
python main.py

📌 You can now interact with Jarvis via a graphical window.
Try typing:
send email to your@email.com subject Test body Hello!
send Hello World to telegram
read file notes.md
weather in tel aviv