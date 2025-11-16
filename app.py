from openai import OpenAI
from apikey import api_data
import speech_recognition as sr
import pyttsx3
import webbrowser

client = OpenAI(api_key=api_data)
MODEL = "gpt-4o-mini"  

# TEXT TO SPEECH ENGINE
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# OPENAI CHAT REPLY FUNCTION

def Reply(question):
    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are a friendly AI voice assistant."},
                {"role": "user", "content": question}
            ]
        )
        return completion.choices[0].message.content

    except Exception as e:
        print("API ERROR:", e)
        return "Sorry, I couldn't connect to the server."

# VOICE INPUT FUNCTION

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=0.7)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print("You said:", query)
        return query

    except:
        print("Say that again...")
        return "none"

# MAIN PROGRAM LOOP
if __name__ == "__main__":

    speak("Hello! I am ready to assist you.")

    while True:
        query = takeCommand().lower()

        if query == "none":
            continue

        # Browser Commands

        if "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")
            continue

        if "open google" in query:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")
            continue

        # Exit
        if "bye" in query or "exit" in query or "stop" in query:
            speak("Goodbye!")
            break

        # CHATGPT RESPONSE
       
        ans = Reply(query)
        print("AI:", ans)
        speak(ans)
