from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt

import json

from .models import AIProject


@csrf_exempt
def update_status(request):

    if request.method != "POST":

        return JsonResponse(
            {
                "success": False
            }
        )


    data = json.loads(
        request.body
    )


    project = AIProject.objects.get(
        id=data["project_id"]
    )


    project.status = data["status"]

    project.save()


    return JsonResponse(
        {
            "success": True
        }
    )