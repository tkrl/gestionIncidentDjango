from django.contrib import admin

from incident.models import Categories, Incidents, Priorites, Statut

# Register your models here.

admin.site.register(Incidents)
admin.site.register(Categories)
admin.site.register(Priorites)
admin.site.register(Statut)