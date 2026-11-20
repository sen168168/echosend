import requests
import sys
import os

TOKEN = os.getenv("TG_TOKEN")
CHAT_ID = os.getenv("TG_CHAT_ID")

def send_file(file_path):
    if not TOKEN or not CHAT_ID:
        print("Missing TG_TOKEN or TG_CHAT_ID")
        return

    url = f"https://api.telegram.org/bot{TOKEN}/sendDocument"
    try:
        with open(file_path, "rb") as f:
            requests.post(
                url,
                data={"chat_id": CHAT_ID},
                files={"document": f}
            )
        print("Sent:", file_path, "to /")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: echosend <filename>")
    else:
        for f in sys.argv[1:]:
            send_file(f)
