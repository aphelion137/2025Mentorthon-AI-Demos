# 트러블슈팅

2025년 5월의 기록은 처음 올린 커밋 3개뿐이라, 당시에 겪은 문제와 해결 과정은 남아 있지 않습니다.  
아래는 모두 **2026-12 정리**에서 다시 실행해 재현하고 고친 것입니다. 확인 환경은 macOS(Apple Silicon), Python 3.12 · 3.13입니다.

---

## 1. 새 환경에서 `pip install -r requirements.txt`가 실패

**상황** 새 가상 환경에 설치하면 `playsound`를 빌드하다 `OSError: could not get source code`로 멈췄습니다.

**원인**
- `playsound==1.3.0`의 설치 스크립트가 자기 소스를 읽어 버전을 알아내는데, Python 3.13에서 이 방식이 실패합니다.
- `audioop-lts` 같은 3.13 전용 패키지가 조건 없이 적혀 있어, 3.12 이하에서는 의존성 계산 자체가 되지 않았습니다.
- macOS에서 `playsound`가 쓰는 `AppKit` 패키지가 목록에 없었습니다.

**해결** `playsound`를 1.2.2로 내리고, 3.13 전용 패키지에 버전 조건을 붙이고, macOS에만 설치되는 `pyobjc` 두 개를 고정 버전으로 더했습니다.

**결과** Python 3.12와 3.13의 빈 환경에서 설치에 성공했습니다. 3.10 · 3.11은 설치 가능 여부만 계산해 확인했습니다.

근거: [5e8c7e8](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/5e8c7e8), [0815439](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/0815439), [cfaa640](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/cfaa640)

## 2. 한글 TTS가 한국어로 읽지 않음

**상황** `tts(kr).py`는 오류 없이 음성 파일을 만들었지만, 그 소리를 한국어 음성 인식에 넣으면 아무 말도 인식되지 않았습니다.

**원인** `gTTS`의 기본 언어는 영어인데 `lang`을 지정하지 않았습니다. `lang='ko'`를 쓴 줄은 주석으로만 있었습니다.

**해결** `lang='ko'`를 지정했습니다.

**결과** 같은 음성 인식에서 `안녕 만나서 반가워`가 그대로 나왔습니다. 파일이 만들어졌다는 것만으로는 잡히지 않는 문제라, 만든 음성을 STT에 되넣어 확인했습니다.

근거: [7d4df38](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/7d4df38)

## 3. OpenCV 얼굴 탐지가 첫 프레임에서 죽음

**상황** `face_detection(OpenCV).py`가 `detectMultiScale`에서 `!empty()` 단언 오류로 끝났습니다.

**원인** 코드가 읽는 `pretrained/haarcascade_frontalface_default.xml`이 저장소에 없었습니다. `CascadeClassifier`는 파일이 없어도 오류를 내지 않아, 한참 뒤의 탐지 호출에서야 드러났습니다.

**해결** 파일이 없으면 `opencv-python` 패키지에 든 같은 파일을 쓰게 했습니다. 직접 받은 파일이 있으면 그대로 씁니다.

**결과** 따로 내려받지 않아도 실행됩니다.

근거: [17f9c2a](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/17f9c2a)

## 4. 객체 탐지의 신뢰도가 0으로만 찍힘

**상황** `object_detection(YOLO).py`가 터미널에 찍는 `Confidence` 값이 쓸모없는 0이었습니다.

**원인** 백분율을 다시 소수로 바꾸는 자리에 나눗셈 `/`가 아니라 몫 연산 `//`를 썼습니다. 1보다 작은 값이 모두 0이 됩니다.

**해결** `/`로 바꿨습니다.

**결과** `0.88`처럼 실제 신뢰도가 찍힙니다.

근거: [4476c27](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/4476c27)

## 5. `.gitignore`가 있는데 `.DS_Store`가 올라감

**상황** `.gitignore`에 `.DS_Store`를 적었는데도 저장소에 올라가 있었습니다.

**원인** 파일 이름이 `.gitignore`가 아니라 앞에 빈칸이 붙은 ` .gitignore`여서 git이 읽지 않았습니다.

**해결** 이름을 고치고, `.DS_Store`는 지우지 않고 `검토필요/`로 옮겼습니다.

**결과** 무시 규칙이 동작합니다.

근거: [720f497](https://github.com/aphelion137/2025Mentorthon-AI-Demos/commit/720f497)
