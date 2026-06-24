from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):

    Phone_no = models.CharField(max_length=15,unique=True)
    image = models.FileField(upload_to='image/',null=True,blank=True)

    def __str__(self):
        return self.username