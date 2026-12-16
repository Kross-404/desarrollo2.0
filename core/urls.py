from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from inventario.api_views import ProductoViewSet, healthz

router = DefaultRouter()
router.register(r"productos", ProductoViewSet, basename="producto")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", LoginView.as_view(template_name="inventario/login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("", include("inventario.urls")),
    path("api/", include(router.urls)),
    path("api/token/", obtain_auth_token, name="api_token"),
    path("healthz/", healthz, name="healthz"),
]