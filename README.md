# 🧠 2025 Mentorthon AI Demos

2025년 5월 고등학생 대상 멘토링톤(2025 제1회 멘토링톤, TeamCodeBridge)에서 보여 준 인공지능 데모 코드 모음입니다.  
텍스트-음성 변환(TTS), 음성-텍스트 변환(STT), 객체 탐지, 얼굴 탐지, 이미지 생성을 각각 짧은 파이썬 파일 하나로 보여 줍니다.

---

## 🖼️ 교안 화면

같은 행사에서 쓴 AI 기술 교안의 일부입니다.

| 음성 합성(TTS) | 얼굴 탐지 |
|---|---|
| ![TTS 기본 코드 슬라이드](docs/images/lecture-tts-code.png) | ![얼굴 탐지 설명 슬라이드](docs/images/lecture-face-detection-concept.png) |

---

## 🚀 실행 방법

Python 3.13에서 확인했습니다. 저장소 폴더 안에서 실행하세요(코드가 상대 경로를 씁니다).

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

파일 이름에 괄호가 있어 따옴표로 감싸야 합니다.

```bash
python "tts(kr).py"
```

웹캠을 쓰는 예제는 `q` 키로 끝냅니다. macOS에서는 터미널에 카메라 권한을 허용해야 합니다.

---

## 📁 프로젝트 구성

```
.
├── tts(kr).py                # 한글 텍스트를 음성으로 변환
├── tts(en).py                # 영어 텍스트를 음성으로 변환
├── stt(kr).py                # 한글 음성을 텍스트로 변환
├── stt(en).py                # 영어 음성을 텍스트로 변환
├── face_detection(OpenCV).py # OpenCV 기반 얼굴 탐지
├── face_detection(YOLO).py   # YOLO 기반 사람 탐지 · 인원 수 표시
├── object_detection(YOLO).py # YOLOv8 실시간 객체 탐지
├── text-to-image.ipynb       # Stable Diffusion 기반 텍스트 → 이미지 생성
├── requirements.txt          # 필요 패키지 목록
├── docs/images/              # 교안 화면
└── 검토필요/                 # 지우지 않고 옮겨 둔 파일
```

---

## 🗣️ Text-to-Speech (TTS)

- **파일**: `tts(kr).py`, `tts(en).py`
- **라이브러리**: `gtts`, `playsound`
- **기능**: 텍스트를 mp3 음성(`hello.mp3`)으로 변환 후 재생
- **필요**: 인터넷 연결(Google 서비스 사용)

---

## 🎤 Speech-to-Text (STT)

- **파일**: `stt(kr).py`, `stt(en).py`
- **라이브러리**: `speech_recognition`, `playsound`
- **기능**: 음성 파일(wav)을 재생한 뒤 텍스트로 변환
- **필요**: 인터넷 연결, 그리고 폴더에 직접 넣는 음성 파일
  - `stt(kr).py` → `hello_ko.wav`
  - `stt(en).py` → `test.wav`

음성 파일이 없으면 macOS에서는 TTS 결과를 바꿔 쓸 수 있습니다.

```bash
python "tts(kr).py" && afconvert -f WAVE -d LEI16 hello.mp3 hello_ko.wav
```

```bash
python "tts(en).py" && afconvert -f WAVE -d LEI16 hello.mp3 test.wav
```

---

## 🧍 Face Detection

- **OpenCV 기반**
  - **파일**: `face_detection(OpenCV).py`
  - **기능**: 웹캠 영상에서 얼굴 탐지
  - **분류기**: `pretrained/haarcascade_frontalface_default.xml`이 있으면 그것을, 없으면 `opencv-python`에 든 같은 파일을 씁니다.

- **YOLO 기반**
  - **파일**: `face_detection(YOLO).py`
  - **기능**: YOLOv8으로 웹캠 속 **사람**(person)을 추적하고 인원 수를 표시합니다. 얼굴 전용 모델이 아니라 사람 전체를 찾습니다.

---

## 📦 Object Detection (YOLO)

- **파일**: `object_detection(YOLO).py`
- **라이브러리**: `ultralytics`, `opencv-python`
- **기능**: YOLOv8로 웹캠 속 객체를 찾아 이름을 표시하고, 터미널에 신뢰도를 출력

YOLO 예제는 처음 실행할 때 `yolov8n.pt`([Ultralytics](https://github.com/ultralytics/assets/releases), 약 6MB)를 `pretrained/`에 자동으로 받습니다.

---

## 🎨 Text-to-Image (Stable Diffusion)

- **파일**: `text-to-image.ipynb` · [Colab에서 열기](https://colab.research.google.com/github/aphelion137/2025Mentorthon-AI-Demos/blob/main/text-to-image.ipynb)
- **라이브러리**: `diffusers`, `transformers`, `safetensors`, `accelerate`
- **모델**: `stabilityai/stable-diffusion-xl-base-1.0`(처음 실행할 때 약 7GB 내려받음)
- **기능**: 텍스트 프롬프트로부터 이미지 생성
- **실행환경**: Google Colab(GPU 필요). `requirements.txt`가 아니라 노트북 첫 칸에서 설치합니다.

![Colab에서 GPU 런타임을 고르는 화면](docs/images/lecture-colab-gpu-setting.png)

---

## 📎 라이센스

MIT License  
해당 프로젝트는 교육용으로 자유롭게 사용할 수 있습니다.

---

## 🙌 기여자

- Lukehan1337(lukehan1337@gmail.com)
