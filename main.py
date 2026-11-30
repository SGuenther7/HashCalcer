
from PyQt6.QtWidgets import QApplication
from widgets import MainWindow

def main():
    app = QApplication([])

    window = MainWindow()
    window.resize(500, 400)
    window.setWindowTitle(f"HashCalcer")
    window.show()

    app.exec()

if __name__ == "__main__":
    main()