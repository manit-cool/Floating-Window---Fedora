import sys
from PySide6.QtCore import Qt, QTimer, QDate

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout
)

class date(QWidget):
    def __init__(self):
        super().__init__()


        # Layout
        layout = QVBoxLayout(self)
        layout.addWidget(self.date_label)

        # Timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_date)
        self.timer.start(1000)

        # Initial update
        self.update_date()

    def update_date(self):
        current_date = QDate.currentDate()
        self.date_label.setText(current_date.toString("MM/dd/yyyy"))