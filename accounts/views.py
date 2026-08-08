from django.shortcuts import render, redirect
from projects.models import AIProject

from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm
)

from django.contrib.auth import (
    login,
    logout
)

from django.contrib.auth.decorators import login_required


# Home page
def home(request):
    return render(request, "home.html")


# Register user
def register_view(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("login")

    else:

        form = UserCreationForm()


    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )


# Login user
def login_view(request):

    if request.method == "POST":

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(
                request,
                user
            )

            return redirect("dashboard")


    else:

        form = AuthenticationForm()


    return render(
        request,
        "login.html",
        {
            "form": form
        }
    )


# Dashboard
@login_required
def dashboard(request):


    projects = AIProject.objects.filter(
        user=request.user
    )


    return render(
        request,
        "dashboard.html",
        {
            "projects": projects
        }
    )

# Logout user
def logout_view(request):

    logout(request)

    return redirect("home")