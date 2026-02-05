from django.shortcuts import render
from django.contrib.auth.views import LoginView

from .forms import AuthentificationCustumForm
# Create your views here.

class CustomLogin(LoginView):
    form_class = AuthentificationCustumForm
    template_name = 'user/login.html'