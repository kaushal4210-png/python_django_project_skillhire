from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
 user = models.OneToOneField(User, on_delete=models.CASCADE)
 resume = models.FileField(upload_to="resumes/", blank=True, null=True)
