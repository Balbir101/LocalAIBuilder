import ollama


def get_models():

    try:

        response = ollama.list()


        models = []


        for model in response.models:

            models.append(
                model.model
            )


        return models


    except Exception as e:

        print(
            "Model check error:",
            e
        )

        return []



def model_exists(model_name):

    models = get_models()


    print(
        "Available models:",
        models
    )


    return model_name in models



def download_model(model_name):

    ollama.pull(
        model_name
    )