from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QLabel, QWidget, QTextEdit
from PySide6.QtCore import Qt
from core.worker import ScanWorker

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Malware Sentinel")
        self.resize(500, 400)
        self.api_key = "" # LEAVE BLANK FOR NOW

        # Layout setup
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        self.drop_label = QLabel("Drag & Drop Files Here")
        self.drop_label.setAlignment(Qt.AlignCenter)
        self.drop_label.setStyleSheet("border: 2px dashed #555; padding: 30px; font-weight: bold;")
        
        self.results_log = QTextEdit()
        self.results_log.setReadOnly(True)

        self.layout.addWidget(self.drop_label)
        self.layout.addWidget(self.results_log)

        self.setAcceptDrops(True)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            event.ignore()

    def dropEvent(self, event):
        files = [u.toLocalFile() for u in event.mimeData().urls()]
        self.results_log.append("<i>Starting Analysis...</i>")
        
        # Start the background worker
        self.worker = ScanWorker(files, self.api_key)
        self.worker.result_ready.connect(self.update_ui)
        self.worker.start()

    def update_ui(self, filename, result):
        color = "red" if "Malicious" in result else "green"
        self.results_log.append(f"<b>{filename}</b>: <font color='{color}'>{result}</font>")