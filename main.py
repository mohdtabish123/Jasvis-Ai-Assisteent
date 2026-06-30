import speech_recognition as sr
import webbrowser as wb
import pyttsx3
import musicLibrary
from google import genai

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def ai(command):
            client = genai.Client(api_key="")

            response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents= command
            )
            return response.text


def processcammand(c):
    if "open google" in c.lower():
        wb.open("https://google.com")
    elif "open youtube" in c.lower():
        wb.open("https://youtube.com")
    elif "open facebook" in c.lower():
        wb.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        wb.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        wb.open(link)
    else:
        speak(ai(c))
         

if __name__ == "__main__":
    speak("Initializing Jarvis...")               

    while True:
        r = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)

            word = r.recognize_google(audio)
            
            c = "introduce tour self"
            if word.lower() == "jarvis":
                try:                    
                    speak("Yes, how can I help you")               
                    with sr.Microphone() as source:
                        print("Jarvis Active....")
                        audio = r.listen(source)
                        command = r.recognize_google(audio)         
                        processcammand(command)
                except:
                    speak(ai(c))

        except Exception as e:
            print(f"Error: {e}")
                             