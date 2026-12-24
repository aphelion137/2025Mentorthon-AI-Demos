"""데모 모드: 카메라 없이 원래 데모 스크립트를 실행하고 결과를 한 페이지에 모은다.

원래 스크립트는 고치지 않는다. 이 실행 안에서만 다음을 바꿔 끼운다.
- 웹캠 → ultralytics 패키지에 든 예시 사진 한 장
- 창 띄우기 → 결과 사진을 demo_output/에 저장
- 소리 재생 → 웹 페이지의 재생 단추
- STT 입력 음성 → demo/의 합성 음성
"""

import contextlib
import html
import io
import os
import runpy
import shutil
import sys
import types
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "demo_output"
(OUT / ".ultralytics").mkdir(parents=True, exist_ok=True)
os.environ["YOLO_CONFIG_DIR"] = str(OUT / ".ultralytics")  # 사용자의 설정 파일을 건드리지 않는다
os.environ["YOLO_VERBOSE"] = "False"

import cv2
import ultralytics

ASSETS = Path(ultralytics.__file__).parent / "assets"
frame_in = None  # 지금 실행하는 데모가 '웹캠'에서 읽을 사진
frame_out = None  # 데모가 화면에 띄우려던 사진


class SampleCamera:
    def __init__(self, *args):
        pass

    def read(self):
        return True, frame_in.copy()

    def set(self, *args):
        return True

    def release(self):
        pass


def keep_frame(_title, frame):
    global frame_out
    frame_out = frame.copy()


cv2.VideoCapture = SampleCamera
cv2.imshow = keep_frame
cv2.waitKey = lambda *args: ord("q")  # 한 장만 처리하고 끝낸다
cv2.destroyAllWindows = lambda: None
sys.modules["playsound"] = types.SimpleNamespace(playsound=lambda *args: None)


def run(script):
    """원래 스크립트를 실행하고 (전역 변수, 출력한 글)을 돌려준다."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        globals_ = runpy.run_path(str(ROOT / script), run_name="__main__")
    return globals_, buf.getvalue()


def esc(text):
    return html.escape(str(text))


def tts(script, name):
    run(script)
    shutil.copy("hello.mp3", name)
    return f'<audio controls src="{name}"></audio>', "음성 파일을 만들었습니다"


def stt(script):
    _, out = run(script)
    text = out.strip().splitlines()[-1]
    return f"<p class='result'>{esc(text)}</p>", text


def vision(script, image, name, describe):
    global frame_in, frame_out
    frame_in, frame_out = cv2.imread(str(ASSETS / image)), None
    assert frame_in is not None, f"예시 사진이 없습니다: {image}"
    globals_, out = run(script)
    cv2.imwrite(name, frame_out)
    summary = describe(globals_, out)
    return f"<p class='result'>{esc(summary)}</p><img src='{name}' alt='{esc(summary)}'>", summary


def objects(_globals, out):
    names = [line.split("-->")[1].strip() for line in out.splitlines() if line.startswith("Class name")]
    scores = [line.split("--->")[1].strip() for line in out.splitlines() if line.startswith("Confidence")]
    return "찾은 객체: " + ", ".join(f"{n} {s}" for n, s in zip(names, scores))


DEMOS = [
    ("한글 TTS", "tts(kr).py", lambda s: tts(s, "tts_kr.mp3")),
    ("영어 TTS", "tts(en).py", lambda s: tts(s, "tts_en.mp3")),
    ("한글 STT", "stt(kr).py", stt),
    ("영어 STT", "stt(en).py", stt),
    ("얼굴 탐지 (OpenCV)", "face_detection(OpenCV).py",
     lambda s: vision(s, "zidane.jpg", "face_opencv.jpg", lambda g, o: f"얼굴로 표시한 곳 {len(g['faces'])}개 (정면 얼굴용이라 놓치거나 잘못 잡기도 합니다)")),
    ("사람 탐지 (YOLO)", "face_detection(YOLO).py",
     lambda s: vision(s, "bus.jpg", "person_yolo.jpg", lambda g, o: f"사람 {len(g['results'][0].boxes)}명")),
    ("객체 탐지 (YOLO)", "object_detection(YOLO).py",
     lambda s: vision(s, "bus.jpg", "object_yolo.jpg", objects)),
]

PAGE = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mentorthon AI Demos · 데모 자료</title>
<style>
body{font-family:system-ui,sans-serif;max-width:760px;margin:32px auto;padding:0 16px;line-height:1.6}
section{border-top:1px solid #ccc;padding:16px 0}
img{max-width:100%}
.note{background:#fff3c4;color:#222;padding:12px 16px;border-radius:8px}
.result{font-weight:600}
code{font-size:.9em}
</style></head><body>
<h1>2025 Mentorthon AI Demos</h1>
<p class="note"><b>데모 자료</b>입니다. 웹캠 대신 ultralytics에 든 예시 사진을, 음성 인식에는 저장소의 합성 음성을 넣었습니다.</p>
BODY
<section><h2>텍스트 → 이미지</h2><p>GPU가 필요해 여기서는 실행하지 않습니다.
<a href="https://colab.research.google.com/github/aphelion137/2025Mentorthon-AI-Demos/blob/main/text-to-image.ipynb">Colab에서 열기</a></p></section>
</body></html>
"""


def main():
    shutil.copy(ROOT / "demo" / "sample_ko.wav", OUT / "hello_ko.wav")
    shutil.copy(ROOT / "demo" / "sample_en.wav", OUT / "test.wav")
    os.chdir(OUT)  # 스크립트가 만드는 파일은 모두 demo_output/에 모인다
    sections, failed = [], 0
    for title, script, demo in DEMOS:
        try:
            body, summary = demo(script)
            print(f"[완료] {title}: {summary}")
        except Exception as error:
            failed += 1
            reason = f"{type(error).__name__}: {error}"
            body = f"<p class='result'>실행하지 못했습니다. 인터넷 연결을 확인하세요.</p><pre>{esc(reason)}</pre>"
            print(f"[실패] {title}: {reason}")
        sections.append(f"<section><h2>{esc(title)}</h2><p><code>{esc(script)}</code></p>{body}</section>")

    page = OUT / "index.html"
    page.write_text(PAGE.replace("BODY", "\n".join(sections)), encoding="utf-8")
    print(f"\n결과 페이지: {page}")
    if "--no-open" not in sys.argv:
        webbrowser.open(page.as_uri())
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
