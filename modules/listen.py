# modules/listen.py
import speech_recognition as sr
from modules.speak import speak

recognizer = sr.Recognizer()

def take_command(timeout=5, phrase_time_limit=8):
    """
    Listen via microphone and return recognized text.
    On failure returns empty string.
    """
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.6)
            print("Listening...")
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"User said: {query}")
            return query
    except sr.WaitTimeoutError:
        print("Listening timed out while waiting for phrase to start")
        return ""
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError as e:
        print("Could not request results; check your network connection:", e)
        speak("Network error. I will respond with offline commands if available.")
        return ""
    except Exception as e:
        print("Microphone error:", e)
        return ""
