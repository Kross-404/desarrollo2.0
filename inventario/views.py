from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm


@login_required
def listar_productos(request):
    productos = Producto.objects.select_related("propietario").all().order_by("id")
    return render(request, "inventario/listar.html", {"productos": productos})


@login_required
def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save(commit=False)
            producto.propietario = request.user
            producto.save()
            return redirect("listar")
    else:
        form = ProductoForm()
    return render(request, "inventario/formulario.html", {"form": form, "titulo": "Nuevo Producto"})


@login_required
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk, propietario=request.user)
    if request.method == "POST":
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect("listar")
    else:
        form = ProductoForm(instance=producto)
    return render(request, "inventario/formulario.html", {"form": form, "titulo": "Editar Producto"})


@login_required
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk, propietario=request.user)
    if request.method == "POST":
        producto.delete()
        return redirect("listar")
    return render(request, "inventario/eliminar.html", {"producto": producto})