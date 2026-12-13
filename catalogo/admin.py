from django.contrib import admin
from .models import Cancion, Pedido

@admin.register(Cancion)
class CancionAdmin(admin.ModelAdmin):
    list_display = ['id', 'titulo', 'artista', 'genero', 'precio']

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'cancion', 'cantidad', 'fecha']