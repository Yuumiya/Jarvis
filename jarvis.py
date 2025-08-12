import speech_recognition as sr
import requests
import threading
import sys
import msvcrt
import subprocess


LLM_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma:2b"


def speak_subprocess(text):
    if not text or not text.strip():
        text = "I have nothing to say."
    print("Jarvis:", text.strip())
    cmd = [
        sys.executable, "-c",
        "import pyttsx3,sys;"
        "e=pyttsx3.init();"
        "voices = e.getProperty('voices');"
        "e.setProperty('voice', [v.id for v in voices if 'Zira' in v.name or 'en_us' in v.id.lower()][0]);"
        "e.setProperty('rate',180);"
        "e.say(sys.argv[1]);"
        "e.runAndWait()",
        text.strip()
    ]
    subprocess.Popen(cmd)


def keyboard_listener(stop_event):
    while not stop_event.is_set():
        if msvcrt.kbhit():
            msvcrt.getch()
            print("\n[Keypress detected] Preparing to answer...")
            stop_event.set()


def transcribe_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... (press any key to stop)")
        stop_event = threading.Event()
        listener_thread = threading.Thread(target=keyboard_listener, args=(stop_event,), daemon=True)
        listener_thread.start()

        try:
            audio = r.listen(source, timeout=None, phrase_time_limit=10)
            if stop_event.is_set():
                print("[Recording Stopped Early]")
            return r.recognize_whisper(audio, model="base")
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
            return None
        except Exception as e:
            print("Error:", e)
            return None
        finally:
            stop_event.set()


def query_llm(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        resp = requests.post(LLM_URL, json=payload)
        return resp.json()["response"]
    except Exception as e:
        print("LLM Error:", e)
        return "Sorry, I encountered an error."


def main():
    speak_subprocess("Hello, I am Jarvis. How can I help you?")
    while True:
        print("\nPress Enter to talk or type 'exit' to quit.")
        cmd = input().strip()
        if cmd.lower() == "exit":
            break

        user_text = transcribe_audio()
        print("You:", user_text)

        if not user_text:
            continue

        response = query_llm(user_text)
        speak_subprocess(response)

if __name__ == "__main__":
    main()
