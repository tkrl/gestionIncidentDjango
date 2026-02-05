

from django import forms
from django.db.models import Model

from .models import Incidents


class IncidentForm(forms.ModelForm):
    class Meta:
        model = Incidents
        fields = ['titre', 'description', 'priorite', 'categorie']