import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import subprocess
import pyttsx3
import whisper

# -------- SETTINGS --------
DURATION = 5
SAMPLE_RATE = 16000
AUDIO_FILE = "input.wav"
SESSION_ID = "voice"

print("🎤 Listening... Speak now.")

# Record audio
recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
sd.wait()
wav.write(AUDIO_FILE, SAMPLE_RATE, recording)

print("✅ Recording saved.")

# -------- LOAD WHISPER MODEL --------
print("🧠 Loading Whisper model (first time takes ~30s)...")
model = whisper.load_model("base")

print("📝 Transcribing...")
result = model.transcribe(AUDIO_FILE)

user_text = result["text"]
print("📝 You said:", user_text)

# -------- SEND TO OPENCLAW --------
command = [
    r"C:\Users\varsh\AppData\Roaming\npm\openclaw.cmd",
    "agent",
    "--local",
    "--session-id", SESSION_ID,
    "--message", user_text
]

result = subprocess.run(
    command,
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="ignore"
)

response_text = result.stdout

print("🤖 JARVIS says:\n", response_text)

# -------- TEXT TO SPEECH --------
engine = pyttsx3.init()
engine.say(response_text)
engine.runAndWait()

print("🔊 Done.")
