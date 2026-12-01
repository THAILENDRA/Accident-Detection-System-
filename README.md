# 🚗 Accident Detection System (CNN)

A deep learning-based road accident detection system that processes video feeds in real time using a **Convolutional Neural Network (CNN)** to detect collisions and automatically dispatch emergency email alerts with location coordinates.

---

### ✨ Key Features
- **Real-Time Collision Detection:** Uses a trained CNN model (TensorFlow/Keras) to classify accident vs. non-accident frames from video streams.
- **Computer Vision Processing:** Captures and preprocesses live or recorded traffic footage using OpenCV.
- **Automated Geolocation:** Fetches incident location details using `geocoder`.
- **Instant Emergency Alerts:** Dispatches automated email notifications to emergency responders via `secure-smtplib`.

---

### 🛠️ Tech Stack & Libraries
- **Language:** Python
- **Deep Learning:** TensorFlow, Keras (CNN)
- **Computer Vision & Data Processing:** OpenCV (`opencv-python`), NumPy, Pandas, Matplotlib
- **Location & Alerting:** Geocoder, `secure-smtplib`

---

### ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Accident-Detection-System
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```
   *(Update `main.py` above with the exact name of your main Python file if it is named differently, such as `app.py` or `detect.py`.)*

---

### 👨‍💻 Author
- **Thailendra Yadav** — [GitHub](https://github.com)
