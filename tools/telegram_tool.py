# tools/telegram_tool.py

import requests

# החלף בפרטים האמיתיים שלך!
TELEGRAM_TOKEN = "7304342037:AAFlqIYohoEqPckudQe9z0_FKe06MnSthKg"
CHAT_ID = "629207728"

def send_telegram_message(text: str) -> str:
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        payload = {
            "chat_id": CHAT_ID,
            "text": text,
        }
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            return "✅ Message sent to Telegram."
        else:
            return f"❌ Telegram API error: {response.text}"
    except Exception as e:
        return f"❌ Failed to send Telegram message: {str(e)}"