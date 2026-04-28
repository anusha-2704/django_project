from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    summary = models.TextField()
    education= models.TextField()
    skills=models.TextField()
    projects=models.TextField()

    def __str__(self):
        return self.name