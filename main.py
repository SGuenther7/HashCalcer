
from PyQt6.QtWidgets import QApplication, QWidget
from widgets import MainWindow

def main():
    app = QApplication([])

    window = MainWindow()
    window.setMinimumSize(250,100)
    window.setWindowTitle("HashCalcer")
    window.show()

    app.exec()


if __name__ == "__main__":
    main()