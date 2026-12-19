from django.contrib import admin
from .models import Pieza


@admin.register(Pieza)
class PiezaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'serie', 'estado', 'precio_compra')
    list_filter = ('tipo', 'estado', 'serie')
    search_fields = ('nombre', 'serie')
