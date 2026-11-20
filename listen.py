import os
import time
import requests

TOKEN = os.getenv("TG_TOKEN")
CHAT_ID = os.getenv("TG_CHAT_ID")
URL = f"https://api.telegram.org/bot{TOKEN}"

last_update = 0

def send_msg(text):
    requests.post(f"{URL}/sendMessage", data={
        "chat_id": CHAT_ID,
        "text": text
    })

while True:
    data = requests.get(f"{URL}/getUpdates", params={
        "offset": last_update + 1
    }).json()

    for update in data["result"]:
        last_update = update["update_id"]
        text = update.get("message", {}).get("text", "")

        if text == "/status":
            send_msg("Laptop online ✅")
        elif text == "/help":
            send_msg("Commands: /status, /help")
    
    time.sleep(2)
