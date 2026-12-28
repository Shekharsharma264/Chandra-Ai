import speech_recognition as sr
import webbrowser
import pyttsx3
import config
import os
import sys
from datetime import datetime

recognixer = sr.Recognizer()


def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    del engine


def processCommand(c):
    if c.lower().startswith("site"):
        site = c.lower().split(" ")[1]
        if site in config.sites:
            link = config.sites[site]
            webbrowser.open(link)
        else:
            speak("site not found.")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        if song in config.music:
            link = config.music[song]
            webbrowser.open(link)
        else:
            speak("Song not found.")
    elif "time" in c.lower():
        time = datetime.now().strftime("It is %I:%M %p")
        speak(time)
    elif "date" in c.lower():
        date = datetime.now().strftime("today is %d %B %Y")
        speak(date)
    elif c.lower().startswith("app"):
        app = c.lower().split(" ")[1]
        if app in config.apps:
            link = config.apps[app]
            os.system("start "+link)
        else:
            speak("app not found.")
    elif "stop" in c.lower():
        speak("Bye Bye")
        print("Bye Bye")
        sys.exit()


if __name__ == "__main__":
    speak("Initializing Chandra...")

    while True:
        r = sr.Recognizer()

        print("Recognizing")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2)
                word = r.recognize_google(audio)

                if "chandra" in word.lower():
                    speak("Ya")
                    with sr.Microphone() as source:
                        print("chandra Active...")
                        audio = r.listen(source)
                        command = r.recognize_google(audio)

                        processCommand(command)
        except Exception as e:
            print(f"error:{e}")
