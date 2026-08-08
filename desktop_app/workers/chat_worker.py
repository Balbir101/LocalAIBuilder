from PySide6.QtCore import (
    QObject,
    Signal
)

import ollama



class ChatWorker(QObject):

    token = Signal(str)

    finished = Signal()

    error = Signal(str)



    def __init__(
        self,
        model,
        prompt
    ):

        super().__init__()

        self.model = model
        self.prompt = prompt



    def run(self):

        try:

            response = ollama.chat(

                model=self.model,

                messages=[
                    {
                        "role": "user",
                        "content": self.prompt
                    }
                ],

                stream=True

            )


            for chunk in response:


                text = ""


                if hasattr(
                    chunk,
                    "message"
                ):

                    text = (
                        chunk.message.content
                    )


                elif isinstance(
                    chunk,
                    dict
                ):

                    text = (
                        chunk
                        .get("message", {})
                        .get("content", "")
                    )


                if text:

                    self.token.emit(
                        text
                    )



            self.finished.emit()



        except Exception as e:


            self.error.emit(
                str(e)
            )