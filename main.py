import cv2
import numpy as np
import mss
import pygetwindow as gw
from ultralytics import YOLO

# พยายามโหลด MediaPipe แบบเจาะจงเพื่อแก้ปัญหาใน Python 3.14
try:
    import mediapipe.python.solutions.face_detection as mp_face_detection
    HAS_MEDIAPIPE = True
except (ImportError, AttributeError):
    HAS_MEDIAPIPE = False

def find_chrome_window():
    windows = gw.getWindowsWithTitle('Google Chrome')
    if not windows:
        windows = gw.getWindowsWithTitle('YouTube')
    if windows:
        return windows[0]
    return None

def main():
    if HAS_MEDIAPIPE:
        print("Starting Web Vision Detection (YOLO + MediaPipe Face)...")
        face_detection = mp_face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.5)
    else:
        print("Starting Web Vision Detection (YOLO Only - MediaPipe not supported on this Python version)...")

    # โหลด YOLOv8 Model สำหรับตรวจจับคน
    model = YOLO('yolov8n.pt') 

    with mss.mss() as sct:
        while True:
            window = find_chrome_window()
            if window:
                monitor = {"top": window.top, "left": window.left, "width": window.width, "height": window.height}
            else:
                monitor = sct.monitors[1]

            img = sct.grab(monitor)
            frame = np.array(img)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

            # 1. ตรวจจับคนด้วย YOLO
            results = model(frame, stream=True, verbose=False, classes=[0])

            total_count = 0
            annotated_frame = frame.copy()

            for r in results:
                boxes = r.boxes
                total_count = len(boxes)
                
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                    
                    gender_label = "Person"
                    color = (255, 255, 255) # White

                    # ถ้ามี MediaPipe ให้ลองตรวจจับหน้า
                    if HAS_MEDIAPIPE:
                        person_crop = frame[max(0, y1):min(frame.shape[0], y2), max(0, x1):min(frame.shape[1], x2)]
                        if person_crop.size > 0:
                            rgb_crop = cv2.cvtColor(person_crop, cv2.COLOR_BGR2RGB)
                            face_results = face_detection.process(rgb_crop)
                            if face_results.detections:
                                gender_label = "Person (Face OK)"
                                color = (0, 255, 255) # Yellow

                    # วาดกรอบ
                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
                    cv2.putText(annotated_frame, gender_label, (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            # --- Dashboard ---
            cv2.rectangle(annotated_frame, (0, 0), (280, 100), (0, 0, 0), -1)
            cv2.putText(annotated_frame, f"Total People: {total_count}", (10, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(annotated_frame, f"AI Mode: YOLOv8", (10, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
            cv2.putText(annotated_frame, f"Python: 3.14 (Exp)", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 100, 255), 1)

            cv2.imshow("YouTube Vision Analysis", annotated_frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cv2.destroyAllWindows()
    print("Stopped.")

if __name__ == "__main__":
    main()
