# 💡 Gesture Controlled WiZ Smart Bulb

A computer vision-based application that allows users to control a **WiZ smart bulb** using real-time hand gestures detected via a webcam.

This project combines **Computer Vision + IoT** to create a touchless and intuitive lighting control system.

---

## 🚀 Features

* Real-time hand gesture detection
* Control smart bulb using simple gestures
* Stable gesture recognition to avoid false triggers
* Cooldown mechanism to prevent rapid switching
* Lightweight and fast execution

---

## 📊 App Preview

The system detects hand gestures and controls the bulb accordingly.

### Open Palm Detection (Turn ON)

![alt text](<images/open_palm.png>)

---

### Fist Detection (Turn OFF)

![alt text](<images/close_fist.png>)

---

## 🧠 System Workflow

This project follows a real-time processing pipeline:

1. Capture video from webcam
2. Detect hand landmarks using MediaPipe
3. Identify gesture based on finger positions
4. Apply stability check (1.5 seconds)
5. Send command to WiZ bulb over WiFi

---

## 🤖 Gesture Logic

The system identifies gestures using finger positions:

* **Open Palm ✋** → All fingers up → Turn ON bulb
* **Fist ✊** → All fingers down → Turn OFF bulb

---

## 🛠 Tech Stack

* Python
* OpenCV
* MediaPipe
* pywizlight

---

## 💻 Run the Project Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Aryan-222005/gesture-controlled-bulb.git
```

### 2️⃣ Navigate to the project folder

```bash
cd gesture-controlled-bulb
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Update bulb IP in code

```python
BULB_IP = "192.168.X.X"
```

### 5️⃣ Run the application

```bash
python gesture_bulb.py
```

---

## ⚠️ Requirements

* WiZ Smart Bulb
* Webcam
* Same WiFi network for both bulb and system

---

## 📂 Project Structure

```
gesture-controlled-bulb
│
├── gesture_bulb.py
├── images
│   └── close_fist.png
│   ├── open_palm.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 Future Improvements

* Brightness control using gestures
* Support for multiple gestures
* Mobile app integration
* Voice + gesture hybrid system

---

## 🎯 Learning Outcomes

* Real-time computer vision
* Hand landmark detection
* Gesture recognition logic
* Async device communication
* IoT integration

---

## 👨‍💻 Author

Aryan Singh
B.Tech CSE (AI/ML & Analytics)

---

## ⭐ If you found this useful

Give it a star ⭐ and share feedback!
