import widget_manager
import sys

if __name__ == "__main__":

    app = widget_manager.QApplication(sys.argv)

    window = widget_manager.FloatingWindow()
    window.show()
    window.raise_()
    
    sys.exit(app.exec())