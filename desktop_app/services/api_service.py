import requests


SERVER = "http://127.0.0.1:8000"


def update_status(project, status):

    try:

        requests.post(

            SERVER + "/projects/api/update-status/",

            json={

                "project_id": project["project_id"],

                "status": status

            },

            timeout=5

        )

    except Exception:

        pass