from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
 owner = models.ForeignKey(User,on_delete=models.CASCADE)
 title = models.CharField(max_length=200)
 fee = models.PositiveIntegerField()
 description = models.TextField()
 image = models.ImageField(upload_to='courses/')
