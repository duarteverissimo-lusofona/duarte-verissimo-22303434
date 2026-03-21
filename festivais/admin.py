from django.contrib import admin
from .models import Festival

class FestivalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'data_inicio', 'data_fim', 'local')
    search_fields = ('nome', 'local')


admin.site.register(Festival, FestivalAdmin)

