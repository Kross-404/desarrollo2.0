from rest_framework import permissions


class EsPropietarioOLectura(permissions.BasePermission):
    """
    Usuarios autenticados pueden consultar (GET) y crear (POST).
    Solo el propietario del registro puede modificar (PUT/PATCH) o eliminar (DELETE).
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.propietario == request.user