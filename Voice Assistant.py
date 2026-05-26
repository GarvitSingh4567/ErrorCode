import speech_recognition as sr
import pyttsx3
import webbrowser
from datetime import datetime
import time

# ---------------- ENGINE ----------------

engine = pyttsx3.init('sapi5')

engine.setProperty('rate', 150)

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)

# ---------------- SPEAK FUNCTION ----------------

def speak(text):

    print("Assistant:", text)

    engine.say(text)

    engine.runAndWait()

    engine.stop()

# ---------------- RECOGNIZER ----------------

r = sr.Recognizer()

print("Voice Assistant Started!")

# ---------------- MAIN LOOP ----------------

while True:

    try:

        # SPEAK

        # VERY IMPORTANT
        time.sleep(2)

        # LISTEN
        with sr.Microphone() as source:

            print("Listening...")

            r.adjust_for_ambient_noise(source, duration=1)

            audio = r.listen(source)

        print("Recognizing...")

        text = r.recognize_google(audio).lower()

        print("You said:", text)

        # ---------------- COMMANDS ----------------

        if "youtube" in text:

            speak("Opening YouTube")

            webbrowser.open("https://youtube.com")

        elif "google" in text:

            speak("Opening Google")

            webbrowser.open("https://google.com")

        elif "chat gpt" in text or "chatgpt" in text:

            speak("Opening Chat GPT")

            webbrowser.open("https://chatgpt.com")

        elif "time" in text:

            current_time = datetime.now().strftime("%I:%M %p")

            speak(f"The time is {current_time}")

        elif "stop" in text:

            speak("Goodbye")

            break

        else:

            speak("Command not recognized")

        time.sleep(1)

    except Exception as e:

        print("Error:", e)