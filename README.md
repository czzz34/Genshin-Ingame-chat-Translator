Here is a clean, professional, and well-structured README.md for your project. It includes all your details, fixes the typos, and organizes the setup instructions so other developers (and users) can easily understand and use your tool.

---

# Genshin In-game Chat Translator

An overlay-based translation tool that uses Optical Character Recognition (OCR) to translate foreign languages in the Genshin Impact in-game chat into English.

Genshin Impact currently lacks an official built-in chat translator. This project was created to bridge that gap, making it easier to communicate and understand players from different regions during co-op sessions.

> ⚠️ **Safe & Fair Play:** This tool **does not** manipulate game memory, inject code, or modify any game files. It simply captures a portion of your screen, reads the text via OCR, and displays a transparent overlay over the game chat. It provides no unfair gameplay advantage and is strictly for communication.

---

## ✨ Features

* **Real-Time Translation:** Captures and translates foreign languages into English on the fly.
* **Overlay Display:** Shows translated text directly over the game chat without disrupting your gameplay.
* **100% External:** Zero memory manipulation, keeping your account safe.
* **Future Roadmap:** Plans to add a feature that allows you to type in English and automatically translate/send it back to the other player in their native language.

---

## 🛠️ Required Libraries & Dependencies

Before running the project, you need to install the required Python libraries.

### 1. System Requirements

This project uses **Tesseract OCR** and **EasyOCR** (which utilizes PyTorch).

* Make sure you have [Tesseract OCR](https://www.google.com/search?q=https://github.com/UB-Mannheim/tesseract/wiki) installed on your system and added to your system's PATH.

### 2. Python Packages

Install the required dependencies using pip:

```bash
pip install PyQt5 googletrans==4.0.0-rc1 opencv-python numpy pyautogui easyocr torch

```

*Note: googletrans==4.0.0-rc1 is recommended as it is the most stable version for API calls.*

---

## 🚀 How to Run

1. Clone this repository:
```bash
git clone https://github.com/YourUsername/Genshin-Ingame-chat-Translator.git
cd Genshin-Ingame-chat-Translator


```



```
2. Run the main application script (ensure Genshin Impact is running in Windowed or Borderless Windowed mode):
   ```bash
   python main.py
   

```

---

## 📦 Core Architecture

The project relies on the following standard and third-party libraries:

* **GUI & Overlay:** PyQt5 (QtWidgets, QtGui, QtCore)
* **Screen Capture & Processing:** pyautogui, opencv-python (cv2), numpy
* **Text Recognition (OCR):** easyocr, torch, Tesseract
* **Translation:** googletrans
* **Multi-threading:** threading, time (Ensures the game doesn't lag while processing text)

---

## 🗺️ Future Roadmap

* [ ] **Two-Way Translation:** Ability to type a message in English, translate it automatically, and send it to the chat in the recipient's language.
* [ ] **Auto-detection Optimization:** Faster UI bounding box selection for the chat area.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute to the future roadmap.
