from datetime import datetime

LOG_FILE = "logs/conversations.txt"

def log_conversation(user, response):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"\n[{datetime.now()}]\n")
        f.write(f"User: {user}\n")
        f.write(f"JARVIS: {response}\n")
