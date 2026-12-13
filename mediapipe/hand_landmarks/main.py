import time
from pathlib import Path
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# ---------------- REQUIRED ALIASES ----------------
BaseOptions = python.BaseOptions
HandLandmarker = vision.HandLandmarker
HandLandmarkerOptions = vision.HandLandmarkerOptions
VisionRunningMode = vision.RunningMode

# ---------------- Load Hand Landmarker Model ----------------
model_path = Path(__file__).parent / "hand_landmarker.task"

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(model_path)),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2,
)

landmarker = HandLandmarker.create_from_options(options)

# ---------------- Webcam Input ----------------
cap = cv2.VideoCapture(0)
start_time = time.time()

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Mirror & resize
    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (960, 720))

    # BGR -> RGB -> MediaPipe Image
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    timestamp_ms = int((time.time() - start_time) * 1000)
    result = landmarker.detect_for_video(mp_image, timestamp_ms)

    h, w = frame.shape[:2]

    if result.hand_landmarks:
        for hand_landmarks in result.hand_landmarks:
            # Draw all 21 hand landmarks
            for idx, lm in enumerate(hand_landmarks):
                x, y = int(lm.x * w), int(lm.y * h)
                # Highlight Thumb Tip (4) and Index Tip (8) in red for Air-Pinch testing
                color = (0, 0, 255) if idx in (4, 8) else (0, 255, 0)
                radius = 6 if idx in (4, 8) else 3
                cv2.circle(frame, (x, y), radius, color, -1)

    cv2.imshow("Webcam Hand Landmarks", frame)

    if cv2.waitKey(1) & 0xFF in (27, ord("q")):
        break

cap.release()
landmarker.close()
cv2.destroyAllWindows()