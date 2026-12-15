
from django.db import models


class CategoriaMenu(models.Model):
    nombre = models.CharField(max_length=100, unique=True, verbose_name='Nombre de la categoría')
    icono = models.CharField(max_length=20, default='🍽️', verbose_name='Icono')
    orden = models.IntegerField(default=0, verbose_name='Orden')
    activa = models.BooleanField(default=True, verbose_name='¿Está activa?')

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Categoría del menú'
        verbose_name_plural = 'Categorías del menú'
        ordering = ['orden', 'nombre']


class Plato(models.Model):
    codigo = models.CharField(max_length=50, unique=True, verbose_name='Código del plato')
    nombre = models.CharField(max_length=150, verbose_name='Nombre del plato')
    descripcion = models.TextField(blank=True, verbose_name='Descripción')
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Precio')
    imagen = models.ImageField(upload_to='platos/', blank=True, null=True, verbose_name='Imagen')
    disponible = models.BooleanField(default=True, verbose_name='¿Está disponible?')
    es_vegano = models.BooleanField(default=False, verbose_name='¿Es vegano?')
    categoria = models.ForeignKey(
        CategoriaMenu,
        on_delete=models.CASCADE,
        related_name='platos',
        verbose_name='Categoría'
    )

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'

    class Meta:
        verbose_name = 'Plato'
        verbose_name_plural = 'Platos'


class InfoRestaurante(models.Model):
    nombre_fantasia = models.CharField(max_length=150, verbose_name='Nombre del restaurante')
    direccion = models.CharField(max_length=200, verbose_name='Dirección')
    telefono_reservas = models.CharField(max_length=20, verbose_name='Teléfono de reservas')
    horario_atencion = models.CharField(max_length=200, verbose_name='Horario de atención')
    logo = models.ImageField(upload_to='logos/', blank=True, null=True, verbose_name='Logo')
    abierto_ahora = models.BooleanField(default=True, verbose_name='¿Está abierto?')

    def __str__(self):
        return self.nombre_fantasia

    class Meta:
        verbose_name = 'Información del restaurante'
        verbose_name_plural = 'Información del restaurante'
