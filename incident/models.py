from dataclasses import Field
from pickle import TRUE
from django.contrib.auth.models import User
from django.db import models
from django.db.models.fields import related
from django.utils.text import slugify

from config.settings import AUTH_USER_MODEL

# Create your models here.

class Categories(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField( auto_now=True)

    def __str__(self):
        return self.name

class Priorites(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField( auto_now=True)

    def __str__(self):
        return self.name
    
class Statut(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.name

class Incidents(models.Model):
    titre = models.CharField(max_length = 255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    description = models.TextField()
    priorite = models.ForeignKey(to=Priorites, on_delete=models.PROTECT)
    image = models.ImageField(null=True, blank=True)
    categorie = models.ForeignKey(to=Categories, on_delete=models.PROTECT)
    statut = models.ForeignKey(to=Statut, on_delete=models.CASCADE, blank=True, default=1)
    auteur = models.ForeignKey(to=AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="auteur")
    technicien = models.ForeignKey(to=AUTH_USER_MODEL, on_delete=models.PROTECT, blank=True, related_name="technicien", null=True)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)
    ended_at = models.DateTimeField(blank=True, null=TRUE)
    conseil = models.CharField(max_length = 255, blank=True, null=True);
    solution = models.CharField(max_length = 255, blank=True, null=True);

    def save(self, *args, **kwargs):

        self.slug = slugify(self.titre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titre