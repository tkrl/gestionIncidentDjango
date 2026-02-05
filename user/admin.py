from django.contrib import admin

from user.models import Account, Agence, Service
from django.contrib.auth.admin import UserAdmin

# Register your models here.

admin.site.register(Service)
admin.site.register(Agence)
admin.site.register(Account, UserAdmin)