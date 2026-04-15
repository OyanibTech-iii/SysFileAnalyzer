from PySide6.QtCore import QThread, Signal
from core.scanner import Scanner

class ScanWorker(QThread):
    # Signals to communicate back to the UI
    result_ready = Signal(str, str)  # Sends back (filename, result)
    finished = Signal()

    def __init__(self, file_paths, api_key):
        super().__init__()
        self.file_paths = file_paths
        self.api_key = api_key

    def run(self):
        for path in self.file_paths:
            file_name = path.split('/')[-1]
            file_hash = Scanner.get_file_hash(path)
            result = Scanner.check_virustotal(file_hash, self.api_key)
            self.result_ready.emit(file_name, result)
        self.finished.emit()