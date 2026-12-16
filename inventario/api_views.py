import os
from django.db import connection
from django.http import JsonResponse
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Producto
from .serializers import ProductoSerializer
from .permissions import EsPropietarioOLectura


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.select_related("propietario").all().order_by("id")
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated, EsPropietarioOLectura]

    def perform_create(self, serializer):
        serializer.save(propietario=self.request.user)


def healthz(request):
    """Valida conexión a la base de datos y devuelve el SHA publicado sin exponer secretos."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1;")
        db_ok = True
    except Exception:
        db_ok = False

    commit_sha = os.environ.get("RENDER_GIT_COMMIT", "local-dev")
    return JsonResponse(
        {
            "status": "ok" if db_ok else "error",
            "database": "connected" if db_ok else "unreachable",
            "commit": commit_sha,
        },
        status=200 if db_ok else 503,
    )