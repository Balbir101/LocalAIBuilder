from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from .models import AIProject

from .forms import AIProjectForm
import json

from django.http import JsonResponse, FileResponse

from django.core.files.base import ContentFile



@login_required
def create_project(request):


    if request.method == "POST":

        form = AIProjectForm(request.POST)


        if form.is_valid():

            project = form.save(
                commit=False
            )


            project.user = request.user


            project.save()


            return redirect(
                "dashboard"
            )


    else:

        form = AIProjectForm()


    return render(
        request,
        "create_project.html",
        {
            "form": form
        }
    )



@login_required
def project_detail(request, id):


    project = get_object_or_404(
        AIProject,
        id=id,
        user=request.user
    )


    return render(
        request,
        "project_detail.html",
        {
            "project": project
        }
    )



@login_required
def edit_project(request, id):


    project = get_object_or_404(
        AIProject,
        id=id,
        user=request.user
    )


    if request.method == "POST":

        form = AIProjectForm(
            request.POST,
            instance=project
        )


        if form.is_valid():

            form.save()


            return redirect(
                "project_detail",
                id=project.id
            )


    else:

        form = AIProjectForm(
            instance=project
        )


    return render(
        request,
        "edit_project.html",
        {
            "form": form
        }
    )



@login_required
def delete_project(request, id):


    project = get_object_or_404(
        AIProject,
        id=id,
        user=request.user
    )


    if request.method == "POST":

        project.delete()


        return redirect(
            "dashboard"
        )


    return render(
        request,
        "delete_project.html",
        {
            "project": project
        }
    )
@login_required
def build_ai(request, id):


    project = get_object_or_404(
        AIProject,
        id=id,
        user=request.user
    )


    if request.method == "POST":


        project.status = "creating"

        project.save()



        config = {

            "project_id": project.id,

            "name": project.name,

            "model": project.model,

            "type": "local_ai",

            "version": "1.0"

        }



        filename = (
            f"{project.name}.localai"
        )



        project.config_file.save(

            filename,

            ContentFile(
                json.dumps(config)
            )

        )



        project.status = "created"

        project.save()



    return redirect(
        "project_detail",
        id=project.id
    )
@login_required
def download_ai(request, id):


    project = get_object_or_404(
        AIProject,
        id=id,
        user=request.user
    )


    if project.config_file:


        return FileResponse(

            project.config_file.open("rb"),

            as_attachment=True,

            filename=f"{project.name}.localai"

        )


    return redirect(
        "project_detail",
        id=id
    )