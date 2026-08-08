import json
import shutil
import os



def import_project_config(file_path):

    with open(
        file_path,
        "r"
    ) as file:

        config = json.load(file)


    destination = os.path.join(
        os.getcwd(),
        "project.json"
    )


    shutil.copy(
        file_path,
        destination
    )


    return config