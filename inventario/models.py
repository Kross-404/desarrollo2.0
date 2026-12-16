from django.db import models
from django.contrib.auth.models import User


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=60)
    cantidad = models.PositiveIntegerField(default=0)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    propietario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="productos",
    )

    def __str__(self):
        return f"{self.nombre} ({self.propietario.username})"