# 🖐️ AI Virtual Whiteboard

An AI-powered Virtual Whiteboard that enables users to draw in the air using hand gestures. Built using Python, OpenCV, and MediaPipe, the application tracks hand movements in real time, allowing users to write, draw, erase, recognize basic shapes, and save their work without touching a physical surface.

---

## 📌 Features

- ✨ Real-time hand tracking using MediaPipe
- ✍️ Air drawing with index finger
- 🎨 Multiple brush colors
- 🧽 Eraser tool
- 🔄 Undo & Redo functionality
- 🗑️ Clear canvas
- 💾 Save drawings as images
- 📐 Automatic shape recognition
  - Circle
  - Rectangle
  - Straight Line
- 📊 FPS counter for performance monitoring
- 🖥️ Real-time virtual whiteboard interface

---

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

---

## 📂 Project Structure

```
AI_Virtual_Whiteboard/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── drawing.py
│   ├── gesture_detector.py
│   ├── hand_tracker.py
│   ├── shapes.py
│   ├── toolbar.py
│   └── utils.py
│
├── outputs/
│
└── assets/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI_Virtual_Whiteboard.git
```

Go to the project folder

```bash
cd AI_Virtual_Whiteboard
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install the required packages

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

## 🎮 Controls

| Gesture / Key | Function |
|---------------|----------|
| ☝️ Index Finger | Draw |
| ✌️ Two Fingers | Selection Mode |
| C | Clear Canvas |
| Z | Undo |
| Y | Redo |
| S | Save Drawing |
| Q | Quit Application |

---
