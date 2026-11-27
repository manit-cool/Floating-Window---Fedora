import sys
from PySide6.QtCore import Qt, QTimer

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout
)

class notes(QWidget):
    def __init__(self):
        super().__init__()

        self.boxes = []
        self.box_buttons = []