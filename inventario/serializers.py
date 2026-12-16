from rest_framework import serializers
from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    propietario_username = serializers.ReadOnlyField(source="propietario.username")

    class Meta:
        model = Producto
        fields = ["id", "nombre", "categoria", "cantidad", "precio", "propietario_username"]

    def validate_nombre(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("El nombre no puede estar vacío.")
        return value.strip()

    def validate_categoria(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("La categoría es obligatoria.")
        return value.strip()

    def validate_cantidad(self, value):
        if value < 0:
            raise serializers.ValidationError("La cantidad no puede ser negativa.")
        return value

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0.")
        return value