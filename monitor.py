import os
import time
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv


load_dotenv()

IP = os.getenv("IP")
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")
TO = os.getenv("TO")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")


# Валідація змінних середовища
required_vars = ["IP", "EMAIL", "PASSWORD", "TO", "SMTP_SERVER", "SMTP_PORT"]
missing = [var for var in required_vars if not os.getenv(var)]
if missing:
    print(f"❌ Помилка: відсутні змінні середовища: {', '.join(missing)}")

def ping():
    return os.system(f"ping -n 1 {IP} > nul") == 0

while True:
    if not ping():
        current = time.strftime("%Y-%m-%d %H:%M:%S")

        msg = EmailMessage()
        msg["Subject"] = f"❌ {IP} недоступний"
        msg["From"] = EMAIL
        msg["To"] = TO
        msg.set_content(f"{IP} не відповідає {current}")

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        server.quit()

        print("Email надіслано")
        time.sleep(300)
    else:
        print("OK", time.strftime("%Y-%m-%d %H:%M:%S"))
        time.sleep(30)
