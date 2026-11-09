
# from hashlib import sha256
import hashlib
import math

from PyQt6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel, QHBoxLayout

from os.path import getsize, exists, isdir, isfile
from os import walk


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setCentralWidget(MainWidget())
        self.setAcceptDrops(True)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            event.ignore()

    def dropEvent(self, event):
        files = [u.toLocalFile() for u in event.mimeData().urls()]
        # print(files)
        # for f in files:
        #     if exists(f):
        #         self.centralWidget().addFile(f)
        
        self.centralWidget().addFile([f for f in files if exists(f)])




class MainWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.files = []
        self.files_layout = QVBoxLayout()
        self.files_list = QWidget()
        self.files_list.setLayout(self.files_layout)
        self.layout.addWidget(self.files_list)

        self.bottom_layout = QHBoxLayout()
        self.bottom_widget = QWidget()
        self.bottom_widget.setLayout(self.bottom_layout)
        self.layout.addWidget(self.bottom_widget)

        self.resultLabel = QLabel("Add Files")
        self.bottom_layout.addWidget(self.resultLabel)

        clearButton = QPushButton("Clear")
        clearButton.clicked.connect(self.buttonClear)
        self.bottom_layout.addWidget(clearButton)


    def addFile(self, file: str):
        # print(f"added: {file}")

        if len(self.files) > 1:
            self.buttonClear()

        self.files.append(HashedFile(file))
        self.files_layout.addWidget(self.files[-1])
        self.validateResult()

    def validateResult(self):
        if len(self.files) > 1:

            if all(x == self.files[0] for x in self.files):
                self.resultLabel.text = "Identical" 
                self.resultLabel.setStyleSheet("background-color: limegreen") 
            else:
                self.resultLabel.text = "Different" 
                self.resultLabel.setStyleSheet("background-color: red") 
        else:
            self.resultLabel.text = "Add Files" 
            self.resultLabel.setStyleSheet("background-color: none") 


    def buttonClear(self):
        # print("cleared")
        for file in self.files:
            self.files_layout.removeWidget(file)
            
        self.files.clear()
        self.validateResult()


class HashedFile(QWidget):
    def __init__(self, file_paths: list[str]):
        super().__init__()

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.files = self.getFiles(file_paths)

        if len(file_paths) == 1 and isfile(file_paths[0]):

            self.file_path = file_paths[0]
            parts = self.file_path.replace("\\", "/").split("/")

            self.file_name = parts[-1]
            self.file_directory = "/".join(parts[:-1])
            self.file_type = self.file_name.split(".")[-1]
            self.file_size = getsize(self.file_path)

        else:

           self.file_name = f"{len(self.files)} Files"
           self.file_directory = ""
           self.file_type = "multiple Files"


        self.file_hash, self.file_size = self.calcHashes(self.files)          

        layout.addWidget(QLabel(f"Name: {self.file_name}"))
        layout.addWidget(QLabel(f"Directory: {self.file_directory}"))
        layout.addWidget(QLabel(f"Type: {self.file_type}"))
        layout.addWidget(QLabel(f"Hash: {self.file_hash}"))
        layout.addWidget(QLabel(f"Size: {self.formatBytes(self.file_size)}"))

    def calcHashes(self, files: list[str]) -> tuple[str, int]:
        size = 0
        hash = hashlib.sha256()

        for file in files:
            size += getsize(file)
            with open(file.replace("\\", "/"), "rb") as f:
                hash.update(f.read())

        return hash.hexdigest(), size

    def getFiles(self, files: list[str]) -> list[str]:
        targets = []

        for target in files:
            if isfile(target):
                targets.append(target)
            else:
                for (root, dirs, files) in walk(target):
                    targets += [root + "/" + f for f in files]

        return sorted(targets)

    def formatBytes(self, byte_count: int) -> str:
        suffix = ["B", "KB", "MB", "GB"]
        try:
            index = min(int(math.log10(byte_count) // 3), 3)
        except:
            index = 0
        tmp = f"{byte_count / (1000 ** index)}".split(".")
        return f"{tmp[0]}.{tmp[1][:3]} {suffix[index]}"

    def __eq__(self, other):
        if hasattr(other, "file_hash"):
            return self.file_hash == other.file_hash
        else:
            print("Wrong Type")
            return False


if __name__ == "__main__":
    from main import main
    main()