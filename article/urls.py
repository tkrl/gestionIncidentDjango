from django.urls import path


from . import views

urlpatterns = [
    path('', views.index),
    path('create', views.create),
    path('detail/<int:id>', views.detail),
    path('edit/<int:id>', views.edit),
    path('delete/<int:id>', views.delete)

]