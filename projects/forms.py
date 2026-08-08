from django import forms

from .models import AIProject


class AIProjectForm(forms.ModelForm):

    class Meta:

        model = AIProject

        fields = [
            "name",
            "description",
            "model",
        ]