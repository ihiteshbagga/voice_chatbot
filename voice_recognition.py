import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
import datetime

recognizer = sr.Recognizer()

def speak(text):
    print("Bot:", text)
    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")
    playsound("voice.mp3")
    os.remove("voice.mp3")

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text.lower()
    except:
        return ""

while True:
    mode = input("\nChoose input (v = voice, t = text): ").lower()

    if mode == 'v':
        user = listen()
    else:
        user = input("You: ").lower()

    if user == "":
        speak("I didn't catch that.")

    elif "hello" in user:
        speak("Hello! How can I help you?")

    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + current_time)

    elif "date" in user:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + today)

    elif "bye" in user or "exit" in user:
        speak("Goodbye!")
        break

    else:
        speak("I don't understand that yet.")
