import ollama


def is_ollama_running():

    try:

        ollama.list()

        return True

    except Exception:

        return False



def is_ollama_installed():

    try:

        import shutil

        return shutil.which("ollama") is not None

    except:

        return False



def chat_with_model(
    model,
    message,
    history=None
):

    if history is None:

        history = []


    messages = history.copy()


    messages.append(
        {
            "role": "user",
            "content": message
        }
    )


    response = ollama.chat(

        model=model,

        messages=messages

    )


    return response["message"]["content"]
