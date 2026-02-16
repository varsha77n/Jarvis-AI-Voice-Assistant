import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import pyautogui
import time

# -------------------------
# Initialize TTS
# -------------------------
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

# -------------------------
# Wish User
# -------------------------
def wish_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("Jarvis online. How can I assist you?")

# -------------------------
# Take Command
# -------------------------
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print("You said:", query)
        return query.lower()
    except:
        return ""

# -------------------------
# Execute Command
# -------------------------
def execute_command(query):

    print("Command received:", query)

    # EXIT
    if "exit" in query or "stop" in query:
        speak("Goodbye!")
        exit()

    # OPEN ANY WEBSITE
    elif "open" in query:
        site = query.replace("open", "").strip()
        site = site.replace("jarvis", "").strip()
        speak(f"Opening {site}")
        webbrowser.open(f"https://www.{site}.com")

    # SEARCH ANYTHING
    elif "search" in query:
        search_query = query.replace("search", "").strip()
        speak(f"Searching for {search_query}")
        webbrowser.open(f"https://www.google.com/search?q={search_query}")

    # TYPE ANYTHING
    elif "type" in query:
        text = query.replace("type", "").strip()
        speak("Typing now")
        time.sleep(2)  # 2 sec delay to click text area
        pyautogui.write(text)

    # TIME
    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {current_time}")

    else:
        # Default: Google search
        speak("Searching on Google")
        webbrowser.open(f"https://www.google.com/search?q={query}")

# -------------------------
# Main
# -------------------------
def main():
    wish_user()

    while True:
        query = take_command()

        if not query:
            continue

        if "jarvis" in query:
            query = query.replace("jarvis", "").strip()

        execute_command(query)

# -------------------------
# Run
# -------------------------
if __name__ == "__main__":
    main()
