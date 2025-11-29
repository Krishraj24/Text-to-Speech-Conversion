#Text to speech
import pyttsx3

engine = pyttsx3.init()
text = input("Enter the text you want to hear: ")
engine.say(text)
engine.runAndWait()
