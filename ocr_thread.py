import cv2
import numpy as np
import pyautogui
import easyocr
import torch
import time
import threading
import re
from PyQt5 import QtCore

# 🔥 Check GPU
device = 'cuda' if torch.cuda.is_available() else 'cpu'
print(f"Using device: {device}")

# Load OCR engine once
reader = easyocr.Reader(['en'], gpu=torch.cuda.is_available())


class OCRThread(threading.Thread):
    """Background thread for OCR with clear cycle"""
    def __init__(self, callback, region):
        super().__init__()
        self.callback = callback
        self.running = True
        self.region = region  # (x, y, width, height)

        # Regex for filtering -MM/DD/YYYY HH:MM-
        self.datetime_pattern = re.compile(
            r"-\d{2}/\d{2}/\d{4}\s\d{1,2}:\d{2}-"
        )

    def run(self):
        while self.running:
            # Take screenshot of region
            screenshot = pyautogui.screenshot(region=self.region)
            screen_np = np.array(screenshot)
            gray = cv2.cvtColor(screen_np, cv2.COLOR_RGB2GRAY)

            # Run OCR
            results = reader.readtext(gray, detail=1, paragraph=False)

            rects = []
            for (bbox, text, conf) in results:
                if conf < 0.5:
                    continue
                if len(text.strip()) < 2:
                    continue
                if self.datetime_pattern.fullmatch(text.strip()):
                    continue  # 🔥 Skip datetime strings

                (x1, y1), (_, _), (_, _), (_, _) = bbox
                rects.append(((int(x1), int(y1)), text))

            # Show OCR results on overlay
            QtCore.QMetaObject.invokeMethod(
                self.callback,
                "set_rectangles",
                QtCore.Qt.QueuedConnection,
                QtCore.Q_ARG(list, rects)
            )

            # ⏳ Show text for 8 seconds
            for _ in range(80):  # 80 × 0.1s = 8s
                if not self.running:
                    return
                time.sleep(0.1)

            # 🔥 Clear text after 8s
            QtCore.QMetaObject.invokeMethod(
                self.callback,
                "clear_rectangles",
                QtCore.Qt.QueuedConnection
            )

            # ⏳ Blank overlay for 2 seconds
            for _ in range(20):  # 20 × 0.1s = 2s
                if not self.running:
                    return
                time.sleep(0.1)
