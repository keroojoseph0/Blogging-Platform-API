from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    bio = models.CharField(max_length=150, null=True, blank=True)
    profile_picture = models.ImageField(upload_to='', null=True, blank=True)