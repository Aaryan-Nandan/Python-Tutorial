import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
# import requests
import openai   # use old SDK
# from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init() 
newsapi = "<Your Key Here>"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    # tts = gTTS(text)
    # tts.save('temp.mp3') 
    pygame.mixer.init()
    pygame.mixer.music.load('temp.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    os.remove("temp.mp3") 

def aiProcess(command):
    openai.api_key = "<Your Key Here>"
    # completion = openai.ChatCompletion.create(
        # model="gpt-3.5-turbo",
        # messages=[
            # {"role": "system", "content": "You are Jarvis..."},
            # {"role": "user", "content": command}
        # ]
    # )
    # return completion.choices[0].message["content"]

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        if song in musicLibrary.music:
            webbrowser.open(musicLibrary.music[song])
        else:
            speak("Song not found")
    elif "news" in c.lower():
        # r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        # if r.status_code == 200:
            # articles = r.json().get('articles', [])
            # for article in articles[:5]:
                # speak(article['title'])
    # else:
        output = aiProcess(c)
        speak(output) 

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        r = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            # word = r.recognize_google(audio)
            # if(word.lower() == "jarvis"):
                speak("Ya")
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                    # command = r.recognize_google(audio)
                    # processCommand(command)
        except Exception as e:
            print("Error:", e)
