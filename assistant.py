# assistant.py
import time
from modules.speak import speak
from modules.listen import take_command
from modules.commands import handle_command, show_help

def main():
    speak("Initializing Assistant. Hello Sakshi.")
    print("Assistant started. Say 'help' to get a list of commands or 'exit' to quit.")
    while True:
        query = take_command()
        if not query:
            # fall back to typed input
            print("Couldn't hear you. Type your command (or press enter to skip):")
            query = input("> ").strip()

        if not query:
            # no input, continue listening
            continue

        command = query.lower()

        if 'exit' in command or 'quit' in command or 'stop' in command:
            speak("Goodbye. Have a nice day.")
            break

        if 'help' in command:
            show_help()
            continue

        try:
            handled = handle_command(command)
            if not handled:
                speak("Sorry, I didn't understand that. I will try to search Wikipedia for you.")
                # fallback to wikipedia
                from modules.apis import wiki_summary
                res = wiki_summary(command, sentences=2)
                if res:
                    speak(res)
                else:
                    speak("I couldn't find anything. Please try different words.")
        except Exception as e:
            print("Error while handling:", e)
            speak("Some error occurred while processing your request.")

if __name__ == "__main__":
    main()
