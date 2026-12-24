# pip install opencv-python
# pip install opencv-contrib-python
# pip install ultralytics

import cv2
import os

# (아래의 파일이 같은 폴더에 있어야 함.)
# Haar Casecades란? : OpenCV 제공하는 얼굴, 눈 등에 대한 미리 훈련된 데이터 (XML 파일 형식)
# xml은 opencv 깃허브에서 다운 받을 수 있다.
# https://github.com/opencv/opencv/tree/master/data/haarcascades

cascade_path = "pretrained/haarcascade_frontalface_default.xml"
if not os.path.exists(cascade_path):
    # 직접 받아 두지 않았으면 opencv-python에 함께 들어 있는 같은 파일을 쓴다.
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
faceCascade = cv2.CascadeClassifier(cascade_path)
video_capture = cv2.VideoCapture(0)

while True:
    # Capture frame-by-frame
    ret, frame = video_capture.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(60, 60),
        flags=cv2.CASCADE_SCALE_IMAGE
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # Display the resulting frame
    cv2.imshow('Video', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()