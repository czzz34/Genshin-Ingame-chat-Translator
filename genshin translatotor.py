import sys
from PyQt5 import QtWidgets, QtGui, QtCore
from ocr_thread import OCRThread
from googletrans import Translator


class Overlay(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        # Window settings
        self.setWindowFlags(
            QtCore.Qt.WindowStaysOnTopHint |
            QtCore.Qt.FramelessWindowHint |
            QtCore.Qt.Tool
        )
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setAttribute(QtCore.Qt.WA_TransparentForMouseEvents)

        # Screen geometry (60% width)
        screen = QtWidgets.QApplication.primaryScreen()
        screen_geo = screen.geometry()
        sixty_percent_width = int(screen_geo.width() * 0.6)
        self.setGeometry(0, 0, sixty_percent_width, screen_geo.height())

        # Data
        self.rectangles = []
        self.translator = Translator()
        self.translation_cache = {}
        self.target_lang = "en"  # ✅ change this to any target (e.g. "hi" for Hindi)

        # Start OCR thread
        region = (0, 0, sixty_percent_width, screen_geo.height())
        self.ocr_thread = OCRThread(self, region)
        self.ocr_thread.start()

    @QtCore.pyqtSlot(list)
    def set_rectangles(self, rects):
        translated_rects = []
        for pos, text in rects:
            clean_text = text.strip()
            if not clean_text:
                translated_rects.append((pos, ""))
                continue

            # Normalize key for cache
            cache_key = clean_text.lower()

            if cache_key in self.translation_cache:
                translated = self.translation_cache[cache_key]
            else:
                try:
                    # ✅ Detect source language + translate
                    detected = self.translator.detect(clean_text).lang
                    translated = self.translator.translate(clean_text, src=detected, dest=self.target_lang).text
                    self.translation_cache[cache_key] = translated
                except Exception:
                    translated = clean_text  # fallback if API fails

            translated_rects.append((pos, translated))

        self.rectangles = translated_rects
        self.update()

    @QtCore.pyqtSlot()
    def clear_rectangles(self):
        self.rectangles = []
        self.update()

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.setPen(QtGui.QPen(QtCore.Qt.blue, 2))
        painter.setFont(QtGui.QFont("Arial", 12))

        for (pos, text) in self.rectangles:
            if text:
                x, y = pos
                painter.drawText(x, y, text)

    def closeEvent(self, event):
        if self.ocr_thread.isRunning():
            self.ocr_thread.running = False
            self.ocr_thread.quit()
            self.ocr_thread.wait()
        event.accept()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    overlay = Overlay()
    overlay.show()
    sys.exit(app.exec_())
