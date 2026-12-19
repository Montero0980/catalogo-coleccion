from django.db import models


class Pieza(models.Model):
    TIPO_CHOICES = [
        ('manga', 'Manga'),
        ('figura', 'Figura'),
    ]

    ESTADO_CHOICES = [
        ('coleccion', 'En colección'),
        ('wishlist', 'Wishlist'),
        ('vendido', 'Vendido'),
    ]

    nombre = models.CharField(max_length=150)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='manga')
    serie = models.CharField(max_length=120)
    foto = models.ImageField(upload_to='piezas/', blank=True, null=True)
    precio_compra = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    precio_objetivo = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    fecha_compra = models.DateField(blank=True, null=True)
    estado = models.CharField(max_length=15, choices=ESTADO_CHOICES, default='coleccion')
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creado_en']

    def __str__(self):
        return f"{self.nombre} ({self.serie})"
