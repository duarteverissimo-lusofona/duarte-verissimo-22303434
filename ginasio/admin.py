from django.contrib import admin
from .models import Ginasio

class GinasioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'endereco')
    search_fields = ('nome',)

admin.site.register(Ginasio, GinasioAdmin)

