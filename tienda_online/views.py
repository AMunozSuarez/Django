from django.shortcuts import render
from productos.models import Producto

def index(request):
    """Vista principal de la página de inicio"""
    productos_destacados = Producto.objects.filter(activo=True)[:4]
    context = {
        'productos_destacados': productos_destacados,
        'titulo': 'Tienda Online - Inicio'
    }
    return render(request, 'index.html', context)
