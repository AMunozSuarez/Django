from django.db import models
from django.urls import reverse

class Producto(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre del producto")
    descripcion = models.TextField(verbose_name="Descripción")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    imagen = models.ImageField(upload_to='productos/', verbose_name="Imagen del producto")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock disponible")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    activo = models.BooleanField(default=True, verbose_name="Producto activo")
    
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return self.nombre
    
    def get_absolute_url(self):
        return reverse('productos:detalle', kwargs={'pk': self.pk})
    
    @property
    def precio_formateado(self):
        return f"${self.precio:,.0f}"