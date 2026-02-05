from enum import unique
from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class Agence(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Account(AbstractUser):
    email = models.EmailField(max_length=255, unique=True)
    role = models.CharField(max_length=255)
    service = models.ForeignKey(to=Service, on_delete=models.PROTECT, blank=True, null=True)
    Agence = models.ForeignKey(to=Agence, on_delete=models.PROTECT, blank=True, null=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email