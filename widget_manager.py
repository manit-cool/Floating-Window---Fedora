import sys
import date as date
import clock as clock
from PySide6.QtCore import Qt, QTimer, QTime
from pynput.keyboard import Key, Controller
import subprocess

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)


class DragHeader(QWidget):
    """A custom header that lets us move the window."""

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            window = self.window().windowHandle()

            if window:
                window.startSystemMove()


class FloatingWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowFlags(
            Qt.WindowType.Window
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.setMinimumWidth(300)
        self.build_ui()
        
        self.Clock.start_clock()

    def build_ui(self):
        # Main panel
        self.panel = QFrame()
        self.panel.setObjectName("panel")

        layout = QVBoxLayout(self.panel)
        layout.setContentsMargins(14, 12, 14, 14)

        # Header
        header = DragHeader()
        header_layout = QHBoxLayout(header)
    
        header_layout.addStretch()
        header_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout.addWidget(header)

        # Root layout
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.addWidget(self.panel)

        #Clock
        self.Clock = clock.clock()
        layout.addWidget(self.Clock)
        
        #for the media players
        self.keyboard = Controller()
        
        #last song button
        self.last_track_button = QPushButton("⏮")
        self.last_track_button.setFixedSize(28, 28)
        self.last_track_button.clicked.connect(self.last_Track)
        header_layout.addWidget(self.last_track_button)

        #media player button
        self.media_button = QPushButton("▶⏸")
        self.media_button.setFixedSize(28, 28)
        self.media_button.clicked.connect(self.Media_play)
        header_layout.addWidget(self.media_button)

        #last song button
        self.next_track_button = QPushButton("⏭")
        self.next_track_button.setFixedSize(28, 28)
        self.next_track_button.clicked.connect(self.next_Track)
        header_layout.addWidget(self.next_track_button)


        #close button
        close_button = QPushButton("×")
        close_button.setFixedSize(28, 28)
        close_button.clicked.connect(self.close)
        header_layout.addWidget(close_button)

        #resize button
        self.resized = False
        resize_button = QPushButton("O")
        resize_button.setFixedSize(28, 28)
        resize_button.clicked.connect(self.Resize)
        header_layout.addWidget(resize_button)

        # Styling
        self.setStyleSheet("""
            QWidget {
                color: white;
                font-family: 'Inter';
            }

            QFrame#panel {
                background-color: rgba(10, 29, 40, 235);
                border: 1px solid rgba(255, 255, 255, 35);
                border-radius: 16px;
            }

            QLabel#clock {
                font-size: 20px;
                font-weight: bold;
                padding: -5px;
            }
            
            QPushButton {
                background: transparent;
                border: none;
                font-size: 15px;
                border-radius: 6px;
            }

            QPushButton:hover {
                background-color: rgba(255, 255, 255, 30);
            }
        """)

    def Resize(self):
        if self.resized == False:
            self.resized = True
            self.resize(560, 720)
            #hiding the objects --> main menu
            self.Clock.hide()
            #showing the object --> resized menu
        elif self.resized == True:
            self.resized = False
            self.resize(280,100)
            #hiding the resized menu

            #show the main menu
            self.Clock.show()

    def Media_play(self):
        self.keyboard.tap(Key.media_play_pause)

    def last_Track(self):
        self.keyboard.tap(Key.media_previous)
    
    def next_Track(self):
        self.keyboard.tap(Key.media_next)

# TO BE REMOVED
import widget_manager
import sys

if __name__ == "__main__":

    app = widget_manager.QApplication(sys.argv)

    window = widget_manager.FloatingWindow()
    window.show()
    window.raise_()
    
    sys.exit(app.exec())