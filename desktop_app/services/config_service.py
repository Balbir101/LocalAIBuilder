import json


def load_config(path="project.json"):

    try:

        with open(
            path,
            "r"
        ) as file:

            return json.load(file)


    except Exception as e:

        print(
            "Config error:",
            e
        )

        return None