from langchain_core.runnables import Runnable
from langgraph.graph import StateGraph, END
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from typing import TypedDict

# כלים
from tools.file_tool import read_file
from tools.telegram_tool import send_telegram_message
from tools.email_tool import send_email
from tools.weather_tool import get_weather

# מצב
class AgentState(TypedDict):
    input: str
    output: str
    route: str
    tool_result: str

# מודל LLM – מומלץ להשתמש במודל מעט חזק יותר אם אפשר
llm = Ollama(model="tinyllama")

# Prompt משופר – הוראות ברורות ל־Jarvis
reply_prompt = PromptTemplate.from_template(
    """
You are Jarvis, a helpful and focused AI assistant.
Your job is to respond clearly and concisely.
If the user asks a question, answer it directly.
Do not invent fake conversations or dialogs.
Stick to the facts. Be friendly, brief, and helpful.

User: {input}
Jarvis:"""
)

reply_chain = reply_prompt | llm

# Node של LLM
def llm_node(state: AgentState) -> AgentState:
    response = reply_chain.invoke({"input": state["input"]})
    return {**state, "output": response}

# Router
def route_node(state: AgentState) -> AgentState:
    input_text = state["input"].lower()
    if any(word in input_text for word in ["read", "write", "file", "telegram", "notify", "email", "send mail", "weather"]):
        return {**state, "route": "tool"}
    return {**state, "route": "llm"}

# Node של הכלים
def tool_node(state: AgentState) -> AgentState:
    input_text = state["input"].lower()

    # קריאת קובץ
    if "read" in input_text and (".txt" in input_text or ".md" in input_text):
        for token in input_text.split():
            if token.endswith(".txt") or token.endswith(".md"):
                result = read_file(token)
                return {**state, "output": result}

    # טלגרם
    if "telegram" in input_text or "notify" in input_text:
        message = input_text.replace("send", "").replace("to telegram", "").strip()
        result = send_telegram_message(message)
        return {**state, "output": result}

    # אימייל
    if "email" in input_text or "send mail" in input_text:
        parts = input_text.split(" to ")
        if len(parts) >= 2:
            recipient = parts[1].split(" subject")[0].strip()
            subject = "No Subject"
            body = "No Body"

            if "subject" in input_text:
                subject_part = input_text.split("subject")[1]
                if "body" in subject_part:
                    subject = subject_part.split("body")[0].strip()
                    body = subject_part.split("body")[1].strip()
                else:
                    subject = subject_part.strip()

            result = send_email(recipient, subject, body)
            return {**state, "output": result}
        else:
            return {**state, "output": "❌ Couldn't parse email command"}

    # מזג אוויר
    if "weather" in input_text:
        city = input_text.replace("weather in", "").strip()
        result = get_weather(city)
        return {**state, "output": result}

    return {**state, "output": "🛠 Tool triggered, but unclear what to do."}

# הגדרת גרף הסוכן
def build_graph() -> Runnable:
    builder = StateGraph(AgentState)
    builder.add_node("router", route_node)
    builder.add_node("llm", llm_node)
    builder.add_node("tool", tool_node)
    builder.set_entry_point("router")
    builder.add_conditional_edges(
        "router",
        lambda state: state["route"],
        {
            "llm": "llm",
            "tool": "tool"
        }
    )
    builder.add_edge("llm", END)
    builder.add_edge("tool", END)
    return builder.compile()