import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
import os
import time
import random

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening..")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognising..")
            data = recognizer.recognize_google(audio)
            print(data)
            return data
        except sr.UnknownValueError:
            print("Not Understanding !")
            return ""

def text_to_speech(x):
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")
    engine.setProperty("voice",voices[0].id)   # change [1] if you want female
    engine.setProperty("rate",150)
    engine.say(x)
    engine.runAndWait()

if __name__ == "__main__":
    while True:   # hamesha suno
        data = speech_to_text().lower()

        if "hey peter" in data:
            text_to_speech("Yes, I am listening")

            while True:   # ab commands suno
                data1 = speech_to_text().lower()

                if "your name" in data1:
                    text_to_speech("my name is peter")

                elif "old are you" in data1:
                    text_to_speech("i am two years old")

                elif "time" in data1:
                    time_now = datetime.datetime.now().strftime("%I:%M %p")
                    text_to_speech(time_now)

                elif "google" in data1:
                    webbrowser.open("https://www.google.com")

                elif "facebook" in data1:
                    webbrowser.open("https://www.facebook.com/")

                elif "linkedin" in data1:
                    webbrowser.open("https://www.linkedin.com/")

                elif "youtube" in data1:
                    webbrowser.open("https://www.youtube.com")

                elif "joke" in data1:
                    joke_1 = pyjokes.get_joke(language="en",category="neutral")
                    print(joke_1)
                    text_to_speech(joke_1)

                elif "play song" in data1:
                    address = r"D:\songs"
                    listsong = os.listdir(address)
                    if listsong:
                        song = random.choice(listsong)
                        text_to_speech(f"Playing {song}")
                        os.startfile(os.path.join(address,song))
                    else:
                        text_to_speech("No songs found in the folder")

                elif "exit" in data1:
                    text_to_speech("Thank you, shutting down")
                    exit()

                time.sleep(2)  # thoda delay rakho

        else:
            print("Thanks")