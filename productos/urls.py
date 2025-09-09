from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('lista/', views.lista_productos, name='lista'),
    path('detalle/<int:pk>/', views.detalle_producto, name='detalle'),
]
