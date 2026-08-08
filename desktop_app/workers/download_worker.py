from PySide6.QtCore import QObject, Signal

import ollama


class DownloadWorker(QObject):

    progress = Signal(str)

    finished = Signal()

    error = Signal(str)



    def __init__(self, model):

        super().__init__()

        self.model = model



    def run(self):

        try:

            self.progress.emit(
                f"Starting download: {self.model}"
            )


            stream = ollama.pull(
                self.model,
                stream=True
            )


            for item in stream:

                if "status" in item:

                    self.progress.emit(
                        item["status"]
                    )


            self.finished.emit()


        except Exception as e:

            self.error.emit(
                str(e)
            )