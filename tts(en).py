#pip install gtts
#pip install playsound
#MAC에서는 playsound 작동 안함

from gtts import gTTS
from playsound import playsound

s = gTTS("Hello. Nice to meet you")

s.save('hello.mp3')
playsound('hello.mp3')