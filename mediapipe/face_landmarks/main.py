import time
from pathlib import Path
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# ---------------- REQUIRED ALIASES ----------------
BaseOptions = python.BaseOptions
FaceLandmarker = vision.FaceLandmarker
FaceLandmarkerOptions = vision.FaceLandmarkerOptions
VisionRunningMode = vision.RunningMode

# ---------------- Load Face Landmarker Model ----------------
model_path = Path(__file__).parent / "face_landmarker.task"

options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(model_path)),
    running_mode=VisionRunningMode.VIDEO,
    num_faces=2,  # Set to 2 so you can already test Owner + Shoulder-Surfer detection!
)

landmarker = FaceLandmarker.create_from_options(options)

# ---------------- Webcam Input ----------------
cap = cv2.VideoCapture(0)
start_time = time.time()

# ---------------- Main Loop ----------------
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Mirror the webcam feed and resize
    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (960, 720))

    # Convert BGR -> RGB -> MediaPipe Image
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    # Real elapsed milliseconds (avoids fps=0 crash on webcams)
    timestamp_ms = int((time.time() - start_time) * 1000)

    # Run face landmark detection
    result = landmarker.detect_for_video(mp_image, timestamp_ms)

    h, w = frame.shape[:2]

    if result.face_landmarks:
        for face_landmarks in result.face_landmarks:
            for lm in face_landmarks:
                x = int(lm.x * w)
                y = int(lm.y * h)
                cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

    cv2.imshow("Webcam Face Landmarks", frame)

    # Exit on ESC (or 'q')
    if cv2.waitKey(1) & 0xFF in (27, ord("q")):
        break

# ---------------- Cleanup ----------------
cap.release()
landmarker.close()
cv2.destroyAllWindows()