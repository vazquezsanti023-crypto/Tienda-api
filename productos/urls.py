from rest_framework import routers
from django.urls import path, include
from .views import (
    CategoriaViewSet,
    ProductoViewSet,
    ClienteViewSet,
    PedidoViewSet,
    DetallePedidoViewSet
)

router = routers.DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'clientes', ClienteViewSet)
router.register(r'pedidos', PedidoViewSet)
router.register(r'detalles', DetallePedidoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
