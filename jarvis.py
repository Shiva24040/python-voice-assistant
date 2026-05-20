import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Listening...")

    r.adjust_for_ambient_noise(source, duration=1)

    audio = r.listen(source, timeout=5, phrase_time_limit=5)

try:
    text = r.recognize_google(audio)

    print("You said:", text)

    speak("You said " + text)

except sr.UnknownValueError:
    print("Sorry, I could not understand.")

except sr.RequestError:
    print("Internet connection issue.")

except Exception as e:
    print("Error:", e)