import whisper

model = whisper.load_model("base")

def transcribe(audio_file):
    print("🧠 Transcribing...")
    result = model.transcribe(audio_file)
    text = result["text"]
    print("📝 You said:", text)
    return text
