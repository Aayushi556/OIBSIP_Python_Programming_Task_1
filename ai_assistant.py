
from openai import OpenAI
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# 🔴 YAHAN API KEY DAL
client = OpenAI(api_key="API KEY")

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        speak("Sorry samajh nahi aya")
        return ""

def ask_ai(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You are a helpful voice assistant."},
            {"role":"user","content":question}
        ]
    )
    return response.choices[0].message.content

def wish():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("I am your AI voice assistant. Ask me anything.")

wish()

while True:
    query = listen()

    if query == "":
        continue

    # Basic commands first
    if "time" in query:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("Time is " + time)

    elif "open youtube" in query:
        webbrowser.open("https://youtube.com")

    elif "open google" in query:
        webbrowser.open("https://google.com")

    elif "exit" in query or "stop" in query:
        speak("Bye bye")
        break

    # 🤖 AI MODE
    else:
        speak("Thinking...")
        answer = ask_ai(query)
        speak(answer)
