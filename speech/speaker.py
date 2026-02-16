import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print("🤖 JARVIS says:\n", text)
    engine.say(text)
    engine.runAndWait()
