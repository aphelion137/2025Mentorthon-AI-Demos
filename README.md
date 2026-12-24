# 🧠 2025 Mentorthon AI Demos

고등학생 멘토링톤에서 음성 · 비전 · 생성 AI를 파이썬 파일 하나씩으로 보여 준 데모 모음입니다.

```bash
./demo.sh
```

카메라와 API 키 없이 위 명령 하나로 음성 합성, 음성 인식, 탐지 데모 7개의 결과가 웹 페이지로 열립니다.

<img src="docs/images/demo-result-page.png" alt="데모 결과 페이지: TTS 재생 단추와 STT 인식 결과" width="480">

행사에서 쓴 AI 기술 교안:

| 음성 합성 | 얼굴 탐지 |
|---|---|
| ![TTS 기본 코드 슬라이드](docs/images/lecture-tts-code.png) | ![얼굴 탐지 설명 슬라이드](docs/images/lecture-face-detection-concept.png) |

---

## 무엇을 풀려고 했나

AI를 처음 써 보는 고등학생이 기능을 하나씩 직접 실행해 보고, 팀 프로젝트의 간단한 MVP에 가져다 쓸 수 있게 만든 예제입니다. 그래서 파일 하나가 기능 하나이고, 다른 파일을 불러오지 않습니다.

## 주요 기능

| 파일 | 하는 일 | 쓴 것 |
|---|---|---|
| `tts(kr).py` · `tts(en).py` | 글을 음성 파일(`hello.mp3`)로 만들어 재생 | gTTS, playsound |
| `stt(kr).py` · `stt(en).py` | 음성 파일(wav)을 재생하고 글로 바꿈 | SpeechRecognition(Google) |
| `face_detection(OpenCV).py` | 웹캠에서 정면 얼굴 탐지 | OpenCV Haar 분류기 |
| `face_detection(YOLO).py` | 웹캠 속 **사람**을 추적하고 인원 수 표시 | YOLOv8n |
| `object_detection(YOLO).py` | 웹캠 속 객체 이름 표시, 신뢰도 출력 | YOLOv8n |
| `text-to-image.ipynb` | 글로 그림 만들기 | Stable Diffusion XL, Colab |

`face_detection(YOLO).py`는 이름과 달리 얼굴 전용 모델이 아니라 사람 전체를 찾습니다.

## 구조

```mermaid
flowchart LR
    text[글] --> tts["tts(*).py"] -->|gTTS · 인터넷| mp3[hello.mp3]
    wav[음성 wav] --> stt["stt(*).py"] -->|Google 음성 인식| out1[글]
    cam[웹캠] --> face["face_detection(*).py"] --> box1[상자를 그린 화면]
    cam --> obj["object_detection(YOLO).py"] --> box2[이름과 상자]
    prompt[프롬프트] --> nb["text-to-image.ipynb<br/>Colab GPU"] --> img[그림]
```

```
.
├── tts(kr).py, tts(en).py       # 음성 합성
├── stt(kr).py, stt(en).py       # 음성 인식
├── face_detection(*).py         # 얼굴 · 사람 탐지
├── object_detection(YOLO).py    # 객체 탐지
├── text-to-image.ipynb          # 이미지 생성 (Colab)
├── demo.sh, demo/               # 카메라 없이 보는 데모 모드
├── docs/                        # 트러블슈팅, 화면
└── 검토필요/                # 지우지 않고 옮겨 둔 파일
```

## 쓴 기술과 고른 까닭

- **gTTS**: 무료이고 몇 줄로 음성이 나와 간단한 MVP에 씁니다. 영어 중심이며 인터넷이 필요합니다.
- **SpeechRecognition의 `recognize_google`**: 모델을 내려받지 않고 wav 파일을 글로 바꿉니다. 인터넷이 필요합니다.
- **OpenCV와 YOLO**: 같은 웹캠 탐지를 미리 훈련된 분류기와 신경망 두 가지로 보여 줍니다.
- **Colab**: 이미지 생성은 GPU가 필요해, 무료 T4 GPU를 쓸 수 있는 Colab에서 실행합니다.

아쉬운 점과 다음에 할 것:

- 객체 이름 80개를 코드에 손으로 적었습니다. `model.names`를 쓰면 됩니다.
- 카메라를 열지 못했을 때의 안내가 없습니다.
- 상대 경로를 써서 저장소 폴더 안에서 실행해야 합니다.
- 자동 시험이 없습니다. 데모 모드가 실행 확인을 대신합니다.

---

## 실행 방법

### 필요한 것

- Python 3.10~3.13. 실행 확인은 3.12와 3.13, macOS(Apple Silicon)에서 했습니다.
- 인터넷 연결. 패키지와 모델을 받고, TTS · STT가 Google 서비스를 씁니다.
- API 키와 환경 변수는 없습니다.

### 데모 모드

```bash
git clone https://github.com/aphelion137/2025Mentorthon-AI-Demos.git
```

```bash
cd 2025Mentorthon-AI-Demos && ./demo.sh
```

처음에는 `.venv`를 만들고 패키지를 설치하느라 몇 분 걸립니다. 터미널에 `[완료]`가 7줄 나오고 `demo_output/index.html`이 열리면 된 것입니다.

```
[완료] 한글 STT: 안녕 만나서 반가워
[완료] 영어 STT: Hello nice to meet you
[완료] 사람 탐지 (YOLO): 사람 3명
```

데모 모드는 원래 스크립트를 고치지 않고 그대로 실행합니다. 웹캠 자리에 ultralytics 패키지의 예시 사진을, STT 입력에 `demo/`의 합성 음성을 넣습니다. 이미지 생성은 실행하지 않습니다.

Windows에서는 다음을 차례로 실행합니다. Windows에서 직접 돌려 보지는 못했습니다.

```
py -3.13 -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python demo\demo.py
```

### 웹캠으로 원래 데모 실행

데모 모드를 한 번 실행했다면 가상 환경이 이미 있습니다.

```bash
source .venv/bin/activate
```

파일 이름에 괄호가 있어 따옴표로 감쌉니다. 웹캠 창은 `q`로 닫습니다.

```bash
python "object_detection(YOLO).py"
```

STT는 폴더에 `hello_ko.wav`(한글)나 `test.wav`(영어)를 직접 넣어야 합니다. 저장소의 합성 음성을 써 보려면:

```bash
cp demo/sample_ko.wav hello_ko.wav && python "stt(kr).py"
```

YOLO 예제는 처음 실행할 때 `yolov8n.pt`(약 6MB)를 `pretrained/`에 받습니다. 이미지 생성은 [Colab에서 열어](https://colab.research.google.com/github/aphelion137/2025Mentorthon-AI-Demos/blob/main/text-to-image.ipynb) 런타임 유형을 GPU로 바꾼 뒤 실행합니다. 모델 약 7GB를 받습니다.

![Colab에서 GPU 런타임을 고르는 화면](docs/images/lecture-colab-gpu-setting.png)

### 안 될 때

| 증상 | 해결 |
|---|---|
| `demo.sh`가 없음 | `git switch cleanup/2026-12` |
| `Python 3.10~3.13이 필요합니다` | 해당 버전을 설치하고 다시 실행 |
| TTS · STT만 `[실패]` | 인터넷 연결 확인 |
| 웹캠 예제가 바로 오류로 끝남 | 터미널에 카메라 권한 허용 (macOS: 개인정보 보호 및 보안 → 카메라) |
| `.venv`가 꼬임 | `.venv` 폴더 이름을 바꾸고 `./demo.sh` 다시 실행 |

---

## 팀과 내가 맡은 일

- **행사**: 대학생 봉사 동아리 TeamCodeBridge가 운영한 2025 제1회 멘토링톤. 2025년 5월 22일 · 29일, 교육부 · 한국과학창의재단의 대학생 교육기부 「함성소리」 활동.
- **내가 맡은 일**: AI 기술 교안 작성, 이 데모 코드 정리, 1일차 프로젝트 사례 발표.
- **코드의 바탕**: STT와 탐지 예제는 대학 프로그래밍 수업 예제를 바탕으로 했고, 이미지 생성 코드는 [Stable Diffusion XL 모델 카드](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0)의 예제입니다.
- **2026-12 정리**: 버그 수정, 데모 모드, 문서. AI 코딩 도구의 도움을 받았고 커밋에 표시돼 있습니다.

## 결과

고등학생 6개 조가 이틀 동안 주제를 정해 최종 발표를 했고, 대상 · 최우수상 · 우수상을 한 팀씩 시상했습니다.

## 문서

- [트러블슈팅](docs/TROUBLESHOOTING.md): 설치 실패, 한글 TTS, 분류기 파일 누락 등 5건
- [검토필요 목록](검토필요/목록.md)

---

## 📎 라이센스

MIT License  
해당 프로젝트는 교육용으로 자유롭게 사용할 수 있습니다.

---

## 🙌 기여자

- Lukehan1337(lukehan1337@gmail.com)
