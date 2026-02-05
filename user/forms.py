from cProfile import label
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Account

class AuthentificationCustumForm(AuthenticationForm):
    username = forms.EmailField(label="Email", max_length=254)

    class Meta:
        model = Account
        fields = ['email', 'password']