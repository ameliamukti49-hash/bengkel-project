from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = [
        ('ADMIN', 'Administrator'),
        ('ADVISOR', 'Service Advisor'),
        ('MEKANIK', 'Mekanik'),
    ]

    nama_lengkap = models.CharField(max_length=100)
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='MEKANIK'
    )
    no_hp = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )
    alamat = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"