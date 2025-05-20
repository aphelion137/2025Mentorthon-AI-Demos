# pip install SpeechRecognition
# pip install playsound 

import speech_recognition as sr
import playsound as ps

r = sr.Recognizer()
harvard = sr.AudioFile('test.wav')
ps.playsound('test.wav')
with harvard as source:
    audio = r.record(source)
print(r.recognize_google(audio))