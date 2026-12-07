```markdown
# OpenCV Learning

Hands-on Computer Vision lessons and mini-projects built with **Python**, **OpenCV**, and **MediaPipe**.

---

## Repository Structure

```text
open-cv-learning/
├── L1-what_are_images/            # Image array shapes, dimensions, and NumPy data types
├── L2-Input-Output/               # Reading, writing, and displaying images, videos, and webcam streams
├── L3-basic_operations/           # Resizing and cropping images
├── L4-Colorspaces/                # Converting between color spaces (BGR, RGB, Grayscale, HSV)
├── L5-Blurring/                   # Average blur, Gaussian blur, median blur, and denoising
├── L6-Threshold/                  # Global and adaptive thresholding
├── L7-Edge_Detection/             # Canny edge detection, dilation, and erosion
├── L8-Drawing/                    # Drawing lines, rectangles, circles, and text annotations
├── L9-Contours/                   # Detecting and analyzing object contours
├── Project 1 - Color Dectection/  # Real-time HSV color detection and bounding-box tracking via webcam
├── Project 2 - Face Anonymizer/   # Multi-mode face detection and ROI blurring (image, video, webcam)
├── .gitignore
├── requirements.txt
└── README.md

```

---

## Lessons Overview

| Lesson | Topic | Key Concepts & Functions |
| --- | --- | --- |
| **L1** | What Are Images | Image dimensions (`shape`), channels, and NumPy data types (`dtype`) |
| **L2** | Input / Output | `cv2.imread`, `cv2.imwrite`, `cv2.imshow`, `cv2.VideoCapture` |
| **L3** | Basic Operations | Image resizing (`cv2.resize`) and NumPy slicing for cropping |
| **L4** | Color Spaces | `cv2.cvtColor` across BGR, RGB, Grayscale, and HSV |
| **L5** | Blurring | `cv2.blur`, `cv2.GaussianBlur`, `cv2.medianBlur` for noise removal |
| **L6** | Thresholding | Binary global thresholding (`cv2.threshold`) and `cv2.adaptiveThreshold` |
| **L7** | Edge Detection | `cv2.Canny`, `cv2.dilate`, and `cv2.erode` |
| **L8** | Drawing | Annotating frames with `cv2.line`, `cv2.rectangle`, `cv2.circle`, `cv2.putText` |
| **L9** | Contours | Boundary extraction and filtering with `cv2.findContours` and `cv2.contourArea` |

---

## Projects

### Project 1 — Real-Time Color Detection

Tracks objects of a target color in real time from a live webcam feed using **HSV color space segmentation**:

* Converts BGR webcam frames to HSV (`cv2.cvtColor`) and generates binary masks via `cv2.inRange`.
* Extracts bounding coordinates around the detected color region (`PIL.Image.getbbox`) and draws live tracking rectangles on the video feed.

### Project 2 — Face Anonymizer

Detects human faces using **MediaPipe Face Detection** (`mp.solutions.face_detection`) and anonymizes them with region-of-interest (ROI) blurring:

* Supports three execution modes via CLI flags (`argparse`):
* **Image mode:** Blurs detected faces in a static image and exports `output/output.png`.
* **Video mode:** Processes frames sequentially and saves an anonymized `output/output.mp4`.
* **Webcam mode:** Performs live face detection and anonymization in real time.



---

## Setup & Usage

### 1. Environment Setup

> **Note:** Project 2 uses MediaPipe's `mp.solutions` API (`mediapipe==0.10.18`), which requires **Python 3.11** on Windows.

```bash
py -3.11 -m venv .venv311
.\.venv311\Scripts\Activate.ps1
pip install -r requirements.txt
pip install mediapipe==0.10.18

```

### 2. Running Project 2 (Face Anonymizer)

**Webcam (default):**

```bash
python "Project 2 - Face Anonymizer/main.py"

```

**Single Image:**

```bash
python "Project 2 - Face Anonymizer/main.py" --mode image --filePath "Project 2 - Face Anonymizer/assets/testImg.jpg"

```

**Video File:**

```bash
python "Project 2 - Face Anonymizer/main.py" --mode video --filePath "Project 2 - Face Anonymizer/assets/testVideo.mp4"

```

---

## Tech Stack

* **Python**
* **OpenCV (`opencv-python`)**
* **MediaPipe**
* **NumPy & Pillow**

```