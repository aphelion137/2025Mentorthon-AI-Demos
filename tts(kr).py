#pip install gtts
#pip install playsound
#MAC에서는 playsound 작동 안함

from gtts import gTTS
from playsound import playsound

s = gTTS("안녕. 만나서 반가워", lang='ko')
# s = gTTS("안녕. 만나서 반가워", lang='ko', slow=False)

s.save('hello.mp3')
playsound('hello.mp3')