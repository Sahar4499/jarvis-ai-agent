# tools/email_tool.py

from email.message import EmailMessage
import smtplib
from secrets import EMAIL_ADDRESS, EMAIL_PASSWORD  # ייבוא מהקובץ שלך

def send_email(recipient: str, subject: str, body: str) -> str:
    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = recipient
        msg.set_content(body)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        return f"✅ Email sent to {recipient}"
    except Exception as e:
        return f"❌ Failed to send email: {str(e)}"