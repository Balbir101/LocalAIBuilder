import json


def load_project(file_path):

    with open(file_path, "r") as file:
        project = json.load(file)

    required = [
        "project_id",
        "name",
        "model",
        "version"
    ]

    for field in required:

        if field not in project:
            raise Exception(
                f"Missing '{field}' in project file."
            )

    return project