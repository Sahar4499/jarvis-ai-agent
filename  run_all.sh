#!/bin/bash

echo "📦 Creating virtual environment..."
python3 -m venv venv

echo "✅ Activating virtual environment..."
source venv/bin/activate

echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install langchain langgraph langchain_community wikipedia requests

echo "🚀 Launching Ollama with tinyllama in new terminal..."
osascript -e 'tell application "Terminal" to do script "ollama run tinyllama"'

sleep 5

echo "🤖 Running the LangAgent..."
python main.py