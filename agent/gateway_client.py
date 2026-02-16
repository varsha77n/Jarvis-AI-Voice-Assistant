import subprocess

OPENCLAW_PATH = r"C:\Users\varsh\AppData\Roaming\npm\openclaw.cmd"
SESSION_ID = "voice"

def send_to_agent(message):
    command = [
        OPENCLAW_PATH,
        "agent",
        "--local",
        "--session-id", SESSION_ID,
        "--message", message
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    return result.stdout.strip()
