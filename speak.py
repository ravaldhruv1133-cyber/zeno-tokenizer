
import pyttsx3

def speak(text):
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 165)
        engine.setProperty("volume", 1.0)
        engine.say(text)
        engine.runAndWait()

    except Exception as error:
        print("ZENO Voice Error:", error)

if __name__ == "__main__":
    speak("Hello! I am ZENO. Your personal assistant.")
  
