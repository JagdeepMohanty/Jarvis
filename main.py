import speech_recognition as sr 
import webbrowser
import pyttsx3



recognizer= sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def  processCommand(c):
    print(c)
    pass   

if __name__ == "__main__" :
    #speak("Hello, I am Jagdeep. How can I assist you today?")
    speak("Initializing jarvis.....")
    while True:

       #listen for the word jarvis 
       # obtain audio from the microphone
       r = sr.Recognizer()
        
       print("recognizing")
       try:
            with sr.Microphone() as source:
               print("Listening .......")
               r.adjust_for_ambient_noise(source, duration=0.5)
               audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)
            if "jarvis" in word.lower():
               speak("ya")
                #listen for command
               with sr.Microphone() as source:
                   print("Listening .......")
                   
                   r.adjust_for_ambient_noise(source, duration=0.5)
                   audio = r.listen(source, timeout=2, phrase_time_limit=3)

                   command = r.recognize_google(audio)
                   processCommand(command)
       
       except Exception as e:
            print("Error; {0}".format(e))