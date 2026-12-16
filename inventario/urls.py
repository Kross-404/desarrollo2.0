from django.urls import path
from . import views

urlpatterns = [
    path("", views.listar_productos, name="listar"),
    path("crear/", views.crear_producto, name="crear"),
    path("editar/<int:pk>/", views.editar_producto, name="editar"),
    path("eliminar/<int:pk>/", views.eliminar_producto, name="eliminar"),
]