import sys
from PySide6.QtCore import Qt, QTimer, QTime, QDate

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)

class clock(QWidget):
    def __init__(self):
        super().__init__()
        #clock
        self.clock = QLabel()
        self.clock.setObjectName("clock")
        self.clock.setAlignment(Qt.AlignmentFlag.AlignLeft)

        #date
        self.date_label = QLabel()
        self.date_label.setObjectName("date")
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignTop)

        #layout
        layout = QVBoxLayout(self)
        layout.addWidget(self.clock)
        #timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_clock)

        self.update_clock()

    def start_clock(self):
        self.timer.start(1000)

    def update_clock(self):
        current_time = QTime.currentTime()
        current_date = QDate.currentDate()
        self.clock.setText(current_time.toString("hh:mm:ss") + "    " + current_date.toString("MM/dd/yyyy"))