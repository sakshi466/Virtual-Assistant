# modules/commands.py
import webbrowser
import datetime
import os
from modules.speak import speak
from modules.email_sender import send_email
from modules.apis import wiki_summary, get_weather

OFFLINE_CMDS = {
    "hello": "Hello! How can I help you today?",
    "hi": "Hello! How can I help you today?",
    "who are you": "I am your assistant built by Sakshi.",
    "thank you": "You're welcome!"
}

def show_help():
    text = """I can perform:
- Open websites (open youtube / open google)
- Tell time and date (what's the time)
- Search wikipedia (search wikipedia for python)
- Get weather (weather in Pune)
- Send email (send email to [recipient])
- Create a note (take a note)
- Open applications (open vs code)
Type 'exit' to quit."""
    print(text)
    speak("Here are the things I can do. I have also printed them on screen.")

def _open_website(command):
    if "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
        return True
    if "google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
        return True
    if "github" in command:
        webbrowser.open("https://github.com")
        speak("Opening GitHub.")
        return True
    if "gmail" in command or "mail" in command:
        webbrowser.open("https://mail.google.com")
        speak("Opening Gmail.")
        return True
    return False

def _time_date(command):
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")
        return True
    if "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}")
        return True
    return False

def _app_commands(command):
    # Windows example: code, notepad
    # For cross-platform, use conditional os checks or document as windows-only
    if "vs code" in command or "vscode" in command or "code" in command:
        try:
            os.startfile(r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe")
        except Exception:
            # fallback: try to open directory
            speak("I tried opening VS Code. If it didn't open, please start it manually or update the path.")
        speak("Opening Visual Studio Code.")
        return True
    if "notepad" in command:
        try:
            os.system("notepad")
            speak("Opening Notepad.")
        except Exception:
            speak("Could not open Notepad.")
        return True
    return False

def _email_command(command):
    if "send email" in command or "send an email" in command:
        # interactive flow
        speak("Who is the recipient? Please type the email address.")
        to = input("Enter recipient email: ").strip()
        speak("What should I say in the email?")
        content = input("Enter email content: ").strip()
        try:
            send_email(to, content)
            speak("Email sent successfully.")
        except Exception as e:
            print("Email error:", e)
            speak("I couldn't send the email. Please check the credentials and internet connection.")
        return True
    return False

def _notes_command(command):
    if "take a note" in command or "write a note" in command or "note" in command:
        speak("What should I write?")
        note = input("Note content: ")
        filename = "notes.txt"
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now()}: {note}\n")
        speak("Note saved.")
        print(f"Saved to {filename}")
        return True
    return False

def _wiki_command(command):
    if "wikipedia" in command or "who is" in command or "what is" in command:
        # extract keyword for wikipedia by removing keywords
        # naive extraction:
        query = command.replace("wikipedia", "").replace("search", "").strip()
        if query == "":
            # fallback to ask
            speak("What should I search on Wikipedia? Please type it.")
            query = input("Wiki query: ").strip()
        summary = wiki_summary(query, sentences=2)
        if summary:
            speak("According to Wikipedia,")
            speak(summary)
            return True
        return False
    return False

def _weather_command(command):
    if "weather" in command:
        # expect format "weather in <city>"
        parts = command.split("in")
        city = None
        if len(parts) > 1:
            city = parts[-1].strip()
        else:
            speak("Please type the city name.")
            city = input("City: ").strip()
        weather = get_weather(city)
        if weather:
            speak(weather)
            return True
        else:
            speak("I couldn't fetch weather information.")
            return True
    return False

def handle_command(command: str) -> bool:
    # offline commands first
    for key in OFFLINE_CMDS:
        if key in command:
            speak(OFFLINE_CMDS[key])
            return True

    # Try web/app/time/email/note/wiki/weather
    if _open_website(command):
        return True
    if _time_date(command):
        return True
    if _app_commands(command):
        return True
    if _email_command(command):
        return True
    if _notes_command(command):
        return True
    if _wiki_command(command):
        return True
    if _weather_command(command):
        return True

    # unknown command
    return False
