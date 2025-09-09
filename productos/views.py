from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Producto

def catalogo(request):
    """Vista para mostrar el catálogo de productos"""
    productos = Producto.objects.filter(activo=True)[:4]  # Solo los primeros 4 productos activos
    context = {
        'productos': productos,
        'titulo': 'Catálogo de Productos'
    }
    return render(request, 'productos/catalogo.html', context)

def detalle_producto(request, pk):
    """Vista para mostrar el detalle de un producto específico"""
    producto = get_object_or_404(Producto, pk=pk, activo=True)
    context = {
        'producto': producto,
        'titulo': f'Detalle - {producto.nombre}'
    }
    return render(request, 'productos/detalle.html', context)

def lista_productos(request):
    """Vista para mostrar todos los productos"""
    productos = Producto.objects.filter(activo=True)
    context = {
        'productos': productos,
        'titulo': 'Todos los Productos'
    }
    return render(request, 'productos/lista.html', context)