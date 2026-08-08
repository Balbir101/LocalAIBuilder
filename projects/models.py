from django.db import models

from django.contrib.auth.models import User



class AIProject(models.Model):


    MODEL_CHOICES = [

    ("gemma:2b", "Gemma 2B"),

    ("qwen2.5:3b", "Qwen 2.5 3B"),

    ("llama3.2:3b", "Llama 3.2 3B"),

]

    STATUS_CHOICES = [ 

    ("creating", "Creating Local AI"),

    ("created", "Local AI Created"),

    ("installed", "Installed on Desktop"),

    ("ready", "Ready"),

    ("error", "Error"),

]



    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE

    )



    name = models.CharField(

        max_length=100

    )



    description = models.TextField(

        blank=True

    )



    model = models.CharField(

        max_length=50,

        choices=MODEL_CHOICES,

        default="llama3"

    )



    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default="created",
        

    )
    def get_status_display_text(self):
        return dict(
        self.STATUS_CHOICES
    )[self.status]
    config_file = models.FileField(
        upload_to="configs/",
        null=True,
        blank=True
        )
    



    created_at = models.DateTimeField(

        auto_now_add=True

    )
    


    def __str__(self):

        return self.name
    