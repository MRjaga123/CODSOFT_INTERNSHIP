# Face Detection and Recognition

## 📌 Project Overview
This project demonstrates how to build an AI application that can:
- **Detect faces** in images or video streams using pre-trained models (Haar Cascades from OpenCV).
- **Recognize faces** by comparing them with known identities using the `face_recognition` library.

It is designed as a beginner-friendly project for Python developers exploring AI and computer vision.

---

## ⚙️ Features
- Detects faces in images and live webcam feed.
- Draws bounding boxes around detected faces.
- Recognizes and labels known faces using simple embeddings.
- Easy to extend with more identities or advanced models (e.g., ArcFace, Siamese networks).

---

## 🛠️ Requirements
Install the following Python libraries:

```bash
pip install opencv-python
pip install face-recognition
