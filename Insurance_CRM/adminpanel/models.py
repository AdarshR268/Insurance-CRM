from django.db import models
from accounts.models import CustomUser


class Campaign(models.Model):

    name = models.CharField(max_length=200)
    place = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    image = models.ImageField(upload_to='campaigns/',null=True,blank=True)
    assigned_agents = models.ManyToManyField(CustomUser,related_name='campaigns',limit_choices_to={'is_staff': 0})
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name