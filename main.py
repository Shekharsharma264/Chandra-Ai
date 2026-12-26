import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

recognixer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musicLibrary.music[song]
        webbrowser.open(link)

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
                        command=r.recognize_google(audio)

                        processCommand(command)
        except Exception as e:
            print(f"error:{e}")
