from django.db import models
from django.contrib.auth.models import User

from config.settings import AUTH_USER_MODEL
# Create your models here.

class Article(models.Model):
    titre = models.CharField(max_length = 255)
    quantite = models.IntegerField()
    auteur = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.titre