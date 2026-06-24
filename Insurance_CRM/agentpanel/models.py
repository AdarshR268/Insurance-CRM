from django.db import models
from accounts.models import CustomUser
from adminpanel.models import Campaign


class Client(models.Model):

    INSURANCE_CHOICES = (
        ('YES', 'Yes'),
        ('NO', 'No'),
    )

    name = models.CharField(
        max_length=200
    )

    email = models.EmailField(
        unique=True
    )

    phone_no = models.CharField(
        max_length=15
    )

    aadhaar = models.CharField(
        max_length=12
    )

    pan = models.CharField(
        max_length=10
    )

    income = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    childrens = models.IntegerField(
        default=0
    )

    job = models.CharField(
        max_length=200
    )

    previous_insurance = models.CharField(
        max_length=10,
        choices=INSURANCE_CHOICES,
        default='NO'
    )

    address = models.TextField(
        null=True,
        blank=True
    )

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE
    )

    added_by = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name