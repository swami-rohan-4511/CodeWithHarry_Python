import pyjokes
import pyttsx3
engine = pyttsx3.init()
joke=pyjokes.get_joke()
print(joke)
voices = engine.getProperty('voices')  

engine.setProperty('voice', voices[1].id) 
engine.say(joke)
engine.runAndWait()