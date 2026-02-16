import os
import datetime

def handle_system_command(text):
    text = text.lower()

    if "open chrome" in text:
        os.system("start chrome")
        return "Opening Chrome."

    elif "open vs code" in text:
        os.system("code")
        return "Opening VS Code."

    elif "what is the date" in text:
        today = datetime.date.today()
        return f"Today is {today}."

    elif "shutdown system" in text:
        os.system("shutdown /s /t 5")
        return "Shutting down in 5 seconds."

    else:
        return None
