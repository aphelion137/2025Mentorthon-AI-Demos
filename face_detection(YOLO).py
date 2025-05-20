#pip install opencv-python
#pip install ultralytics
#pip install torch torchvision torchaudio

import cv2
from ultralytics import YOLO

# (아래의 파일이 같은 폴더에 있어야 함.)
# pretrained 파일 다운: https://huggingface.co/Ultralytics/YOLOv8/blob/main/yolov8n.pt
model = YOLO('pretrained/yolov8n.pt')
print(model.names)
webcamera = cv2.VideoCapture(0)

while True:
    success, frame = webcamera.read()
    results = model.track(frame, classes=0, conf=0.8, imgsz=480)
    cv2.putText(frame, f"Total: {len(results[0].boxes)}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    cv2.imshow("Live Camera", results[0].plot())
    if cv2.waitKey(1) == ord('q'):
        break

webcamera.release()
cv2.destroyAllWindows()