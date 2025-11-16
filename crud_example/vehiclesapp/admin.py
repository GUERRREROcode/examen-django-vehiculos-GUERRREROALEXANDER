from django.contrib import admin
from .models import Vehiculo

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('id', 'marca', 'modelo', 'año', 'precio')
    list_filter = ('marca', 'año')
    search_fields = ('marca', 'modelo')
