
from django.contrib import admin
from .models import CategoriaMenu, Plato, InfoRestaurante


@admin.register(CategoriaMenu)
class CategoriaMenuAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'icono', 'orden', 'activa')
    search_fields = ('nombre',)
    list_filter = ('activa',)


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'codigo', 'nombre', 'precio',
        'categoria', 'disponible', 'es_vegano'
    )
    search_fields = ('codigo', 'nombre')
    list_filter = ('disponible', 'es_vegano', 'categoria')


@admin.register(InfoRestaurante)
class InfoRestauranteAdmin(admin.ModelAdmin):
    list_display = (
        'nombre_fantasia', 'direccion',
        'telefono_reservas', 'abierto_ahora'
    )
    search_fields = ('nombre_fantasia',)
    list_filter = ('abierto_ahora',)
