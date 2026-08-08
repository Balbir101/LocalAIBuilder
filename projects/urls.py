from django.urls import path

from . import views
from . import api


urlpatterns = [

    path(
        "api/update-status/",
        api.update_status,
        name="update_status"
    ),


    path(
        "create/",
        views.create_project,
        name="create_project"
    ),


    path(
        "<int:id>/build/",
        views.build_ai,
        name="build_ai"
    ),


    path(
        "<int:id>/download/",
        views.download_ai,
        name="download_ai"
    ),


    path(
        "<int:id>/edit/",
        views.edit_project,
        name="edit_project"
    ),


    path(
        "<int:id>/delete/",
        views.delete_project,
        name="delete_project"
    ),


    path(
        "<int:id>/",
        views.project_detail,
        name="project_detail"
    ),

]