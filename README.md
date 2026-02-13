# 🎤 AI Voice Assistant (Python)

A simple **Voice Assistant** built using Python that can:
- Listen to your voice 🎧
- Speak responses 🔊
- Tell time ⏰
- Open websites 🌐
- Answer questions using AI 🤖

This project combines **Speech Recognition + Text To Speech + OpenAI API**.

---

## ✨ Features

- Voice command recognition
- Text-to-speech response
- Open YouTube and Google
- Tell current time
- Ask anything using AI
- Continuous listening loop
- Beginner friendly project

---

## ⚙️ Technologies Used

- Python
- SpeechRecognition
- Pyttsx3
- OpenAI API
- Webbrowser

---

## 📦 Requirements

Install required libraries:

pip install openai speechrecognition pyttsx3 pyaudio

If PyAudio fails (Windows):

pip install pipwin  
pipwin install pyaudio

---

## 🔑 Add Your OpenAI API Key

Open the Python file and replace this line:

client = OpenAI(api_key="API KEY")

with your API key:

client = OpenAI(api_key="your_api_key_here")

Get API key from:  
https://platform.openai.com/api-keys

---

## ▶️ How to Run

1. Download or clone the repository  
2. Open terminal in project folder  
3. Run the program:

python voice_assistant.py

Speak after you see **Listening...**

---

## 🗣️ Example Commands

What is the time → Tells current time  
Open YouTube → Opens YouTube  
Open Google → Opens Google  
Ask any question → AI answers  
Stop / Exit → Closes assistant

---

## 🧠 How It Works

1. Microphone listens to your voice  
2. SpeechRecognition converts speech → text  
3. Program checks basic commands  
4. If no command matches → sends question to AI  
5. AI response is spoken using pyttsx3  

---

## ⚠️ Notes

- Requires working microphone  
- Needs internet for AI responses  
- Works best in quiet environment  

---

## 💡 Future Improvements

- Add wake word (Hey Assistant)  
- Add music player  
- Add weather info  
- Add reminders  
- Add GUI  

---

## 👩‍💻 Author

Made with ❤️ using Python & AI  

⭐ If you like this project, give it a star on GitHub!
