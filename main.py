import tkinter as tk
from PIL import Image, ImageTk
from assistant_graph import build_graph

# יצירת הגרף
graph = build_graph()

# הפעלת הסוכן
def run_agent():
    user_input = entry.get()
    if not user_input.strip():
        return

    chat_log.insert(tk.END, f"You: {user_input}\n")
    state = {"input": user_input, "output": "", "route": "", "tool_result": ""}
    result = graph.invoke(state)

    chat_log.insert(tk.END, f"Jarvis: {result['output']}\n\n")
    entry.delete(0, tk.END)

# הגדרת חלון
window = tk.Tk()
window.title("Jarvis - AI Assistant")

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
window.resizable(False, False)

# רקע
bg_image = Image.open("jarvis_bg.jpg")
bg_image = bg_image.resize((WINDOW_WIDTH, WINDOW_HEIGHT), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(window, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# תיבת צ'אט – מוקטנת ומונמכת
chat_log = tk.Text(
    window,
    bg="#1E1E1E",
    fg="#00FFAA",
    font=("Courier New", 12),
    wrap=tk.WORD
)
chat_log.place(relx=0.05, rely=0.20, relwidth=0.9, relheight=0.55)
chat_log.insert(tk.END, "Jarvis: Hello! I'm Jarvis, your AI assistant. How can I help you?\n\n")

# שדה קלט
entry = tk.Entry(window, bg="white", fg="black", font=("Helvetica", 14))
entry.place(relx=0.05, rely=0.78, relwidth=0.75, relheight=0.06)
entry.focus()

# כפתור שליחה
send_button = tk.Button(
    window,
    text="Send",
    command=run_agent,
    font=("Helvetica", 12, "bold"),
    bg="#007ACC",
    fg="white"
)
send_button.place(relx=0.82, rely=0.78, relwidth=0.13, relheight=0.06)

# הפעלת חלון
window.mainloop()