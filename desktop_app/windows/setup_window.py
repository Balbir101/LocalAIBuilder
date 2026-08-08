from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QFileDialog
)

from PySide6.QtCore import QThread


from services.ollama_service import (
    is_ollama_installed,
    is_ollama_running
)


from services.model_service import (
    model_exists
)


from services.project_service import (
    load_project
)


from services.api_service import (
    update_status
)


from workers.download_worker import (
    DownloadWorker
)


from windows.chat_window import (
    ChatWindow
)



class SetupWindow(QWidget):


    def __init__(
        self,
        project_file=None
    ):

        super().__init__()


        self.setWindowTitle(
            "Local AI Builder"
        )


        self.resize(
            500,
            450
        )


        self.model = "gemma:2b"

        self.project = None

        self.thread = None

        self.worker = None

        self.chat = None



        if project_file:

            try:

                self.project = load_project(
                    project_file
                )


                self.model = self.project.get(
                    "model",
                    "gemma:2b"
                )


            except Exception as e:

                print(
                    "Project load error:",
                    e
                )



        self.title = QLabel(
            """
Welcome to Local AI Builder

Private AI running locally.
"""
        )


        if self.project:

            self.status = QLabel(
                f"""
Project Loaded:

{self.project["name"]}

Model:
{self.model}
"""
            )

        else:

            self.status = QLabel(
                "No project loaded"
            )



        self.import_button = QPushButton(
            "Import AI Project"
        )


        self.import_button.clicked.connect(
            self.import_project
        )



        self.button = QPushButton(
            "Start Setup"
        )


        self.button.clicked.connect(
            self.start_setup
        )



        layout = QVBoxLayout()


        layout.addWidget(
            self.title
        )


        layout.addWidget(
            self.status
        )


        layout.addWidget(
            self.import_button
        )


        layout.addWidget(
            self.button
        )


        self.setLayout(
            layout
        )



    def import_project(self):


        file, _ = QFileDialog.getOpenFileName(

            self,

            "Open Local AI Project",

            "",

            "Local AI Project (*.localai)"

        )


        if file:


            self.project = load_project(
                file
            )


            self.model = self.project.get(
                "model",
                "gemma:2b"
            )


            self.status.setText(

                f"""
Project Loaded:

{self.project["name"]}

Model:
{self.model}
"""
            )
    def start_setup(self):


        self.button.setEnabled(
            False
        )


        self.status.setText(
            "Checking Ollama..."
        )



        if not is_ollama_installed():


            self.status.setText(
                """
❌ Ollama is not installed

Install Ollama first.
"""
            )


            self.button.setEnabled(
                True
            )

            return



        if not is_ollama_running():


            self.status.setText(
                """
⚠ Ollama is not running

Open Ollama and try again.
"""
            )


            self.button.setEnabled(
                True
            )

            return



        self.status.setText(
            """
✓ Ollama ready

Checking AI model...
"""
        )



        if model_exists(
            self.model
        ):


            self.update_ready_status()

            self.finish_setup()

            return



        self.status.setText(
            f"""
✓ Ollama ready

Model {self.model}
not installed.
"""
        )


        self.button.setEnabled(
            True
        )


        self.button.setText(
            "Download Model"
        )



        try:

            self.button.clicked.disconnect()

        except:

            pass



        self.button.clicked.connect(
            self.download_model
        )





    def download_model(self):


        self.button.setEnabled(
            False
        )


        self.status.setText(
            "Downloading model..."
        )



        self.thread = QThread()



        self.worker = DownloadWorker(
            self.model
        )


        self.worker.moveToThread(
            self.thread
        )



        self.thread.started.connect(
            self.worker.run
        )


        self.worker.progress.connect(
            self.update_progress
        )


        self.worker.finished.connect(
            self.download_finished
        )


        self.worker.error.connect(
            self.download_error
        )



        self.thread.start()





    def update_progress(
        self,
        message
    ):


        self.status.setText(
            message
        )





    def download_finished(self):


        self.cleanup_thread()


        self.update_ready_status()


        self.finish_setup()





    def download_error(
        self,
        error
    ):


        self.status.setText(
            f"""
❌ Download Error:

{error}
"""
        )


        self.cleanup_thread()


        self.button.setEnabled(
            True
        )
    def update_ready_status(self):


        if self.project:


            try:

                update_status(

                    self.project,

                    "ready"

                )


            except Exception as e:

                print(
                    "Status update failed:",
                    e
                )





    def finish_setup(self):


        self.status.setText(

            """
✓ Local AI Ready 🚀
"""

        )


        self.button.setEnabled(
            True
        )


        self.button.setText(
            "Open AI"
        )



        try:

            self.button.clicked.disconnect()

        except:

            pass



        self.button.clicked.connect(
            self.open_chat
        )





    def open_chat(self):


        self.chat = ChatWindow(

            self.project

        )


        self.chat.show()





    def cleanup_thread(self):


        if self.thread:


            self.thread.quit()


            self.thread.wait()


            self.thread.deleteLater()


            self.thread = None