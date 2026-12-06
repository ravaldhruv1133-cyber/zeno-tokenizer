
import speech_recognition as sr

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("ZENO: I am listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        print("ZENO: Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        print("ZENO: Speech service is unavailable.")
        return ""

if __name__ == "__main__":
    listen()
  
