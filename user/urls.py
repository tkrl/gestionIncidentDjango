from django.urls import URLPattern, path
from .views import CustomLogin

urlpatterns = [
    path('login', CustomLogin.as_view())
]