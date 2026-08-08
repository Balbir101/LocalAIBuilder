from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton
)

from services.ollama_service import chat_with_model



class ChatWindow(QWidget):


    def __init__(self, project):

        super().__init__()


        # Safety check if project is missing
        if project is None:

            project = {
                "name": "Local AI",
                "model": "gemma:2b"
            }


        self.project = project


        self.model = self.project.get(
            "model",
            "gemma:2b"
        )


        self.history = []


        self.setWindowTitle(
            self.project.get(
                "name",
                "Local AI"
            )
        )


        self.resize(
            700,
            600
        )


        self.chat_box = QTextEdit()

        self.chat_box.setReadOnly(
            True
        )


        self.input_box = QLineEdit()


        self.input_box.setPlaceholderText(
            "Ask your local AI..."
        )


        self.send_button = QPushButton(
            "Send"
        )


        self.send_button.clicked.connect(
            self.send_message
        )


        layout = QVBoxLayout()


        layout.addWidget(
            self.chat_box
        )


        layout.addWidget(
            self.input_box
        )


        layout.addWidget(
            self.send_button
        )


        self.setLayout(
            layout
        )


        self.chat_box.append(
            f"""
{self.project.get("name", "Local AI")} is ready 🚀

Model:
{self.model}
"""
        )



    def send_message(self):


        text = self.input_box.text().strip()


        if not text:

            return



        self.chat_box.append(
            f"\nYou: {text}"
        )


        self.input_box.clear()



        try:


            answer = chat_with_model(

                self.model,

                text,

                self.history

            )


            self.history.append(

                {
                    "role": "user",
                    "content": text
                }

            )


            self.history.append(

                {
                    "role": "assistant",
                    "content": answer
                }

            )


            self.chat_box.append(

                f"\nAI: {answer}"

            )



        except Exception as e:


            self.chat_box.append(

                f"\nError: {e}"

            )