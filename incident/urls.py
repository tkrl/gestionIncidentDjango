from django.urls import path

from . import views

urlpatterns = [
    path('', views.index),
    path('create', views.create),
    path('show/<int:id>', views.show),
    path('edit/<int:id>', views.update),
    path('resolution/<int:id>', views.resolution),
    path('cloture/<int:id>', views.cloture),
    path('clotureAccepte/<int:id>', views.clotureAccepte),
    path('clotureRejete/<int:id>', views.clotureRejete),
    path('encour/<int:id>', views.encour),
]