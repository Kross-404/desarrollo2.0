from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Producto


class ProductoAPISecurityTests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="usuario1", password="Password123!")
        self.user2 = User.objects.create_user(username="usuario2", password="Password123!")
        self.producto_u1 = Producto.objects.create(
            nombre="Router MikroTik",
            categoria="Redes",
            cantidad=4,
            precio="85000.00",
            propietario=self.user1,
        )
        self.url_lista = "/api/productos/"
        self.url_detalle = f"/api/productos/{self.producto_u1.id}/"

    def test_1_operacion_valida(self):
        """Usuario autenticado crea un registro válido (201 Created)."""
        self.client.force_authenticate(user=self.user1)
        data = {
            "nombre": "Switch Gestionable",
            "categoria": "Redes",
            "cantidad": 2,
            "precio": "120000.00",
        }
        response = self.client.post(self.url_lista, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Producto.objects.count(), 2)

    def test_2_rechazo_entrada_invalida(self):
        """Entrada inválida es rechazada (400 Bad Request) sin modificar la BD."""
        self.client.force_authenticate(user=self.user1)
        data = {"nombre": "", "categoria": "", "cantidad": -1, "precio": "-50.00"}
        response = self.client.post(self.url_lista, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Producto.objects.count(), 1)

    def test_3_rechazo_sin_autenticacion(self):
        """Petición anónima es rechazada (401 Unauthorized)."""
        response = self.client.get(self.url_lista)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_4_rechazo_usuario_sin_permiso(self):
        """Usuario2 intenta eliminar por ID el recurso de Usuario1 (403 Forbidden)."""
        self.client.force_authenticate(user=self.user2)
        response = self.client.delete(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Producto.objects.count(), 1)