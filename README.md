# 🚦 Smart Traffic Violation Detection System (Raspberry Pi)

Edge AI-based traffic monitoring system built using Raspberry Pi and YOLO.
Detects:
- 🪖 No Helmet
- 👨‍👩‍👦 Triple Riding
- 🔢 Number Plate Recognition
- 📸 Evidence Capture
- 🗄 Violation Logging

## 🧠 Architecture

Camera → YOLO Detection → Violation Logic → ANPR → Evidence Save → Database

## 🛠 Hardware
- Raspberry Pi 4
- USB / IP Camera
- Optional: Coral USB TPU

## 🚀 Installation

```bash
sudo apt update
pip install -r requirements.txt