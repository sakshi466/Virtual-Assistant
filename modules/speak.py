# modules/speak.py
import pyttsx3
import threading

_engine = None
_lock = threading.Lock()

def _init_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        # Optionally adjust voice rate / volume
        rate = _engine.getProperty('rate')
        _engine.setProperty('rate', 160)  # speaking speed
        # You can choose voice gender/voice id if multiple are available
    return _engine

def speak(text: str):
    """Speak text using pyttsx3. Non-blocking wrapper that joins if already speaking."""
    engine = _init_engine()
    def _run():
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("TTS Error:", e)
    # Make sure only one speech thread runs at a time
    with _lock:
        _run()
