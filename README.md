Python Voice Assistant (Beginner Friendly)

This is a simple voice assistant built using Python.
It can take input either through your voice (microphone) or keyboard, and respond back using speech.

The goal of this project is to keep things easy, understandable, and beginner-friendly while still being useful.

What it can do
Listen to your voice and convert it into text
Accept normal text input as well
Speak responses out loud
Answer basic commands using simple logic
Tell you the current time and date
Exit when you say "bye" or "exit"
Technologies used
Python 3
SpeechRecognition – for converting voice to text
gTTS – for converting text to speech
playsound – to play audio
PyAudio – for microphone input
Installation

Run this command to install everything you need:

pip install gtts playsound==1.2.2 speechrecognition pyaudio
How to run
python voice_recognition.py
How it works (simple explanation)
When the program starts, it asks you to choose:
v → speak using microphone
t → type your input
Your input is processed:
Voice is converted into text
Text is used directly
The program checks your input using if-else conditions
It generates a response and speaks it out loud
Things you can try
"hello"
"what is the time"
"what is today's date"
"bye"
About the audio file
The assistant creates a file called voice.mp3 to speak
It gets deleted automatically after playing
So you usually won’t see it in your folder
Important notes
Internet is required (Google services are used)
Make sure your microphone is working
If pyaudio gives issues, you may need to install it manually
