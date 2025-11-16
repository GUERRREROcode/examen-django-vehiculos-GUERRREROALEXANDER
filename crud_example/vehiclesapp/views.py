from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Vehiculo
from .forms import VehiculoForm

def list_view(request):
    vehiculos = Vehiculo.objects.all().order_by('-created_at')
    return render(request, 'vehiclesapp/list_view.html', {'vehiculos': vehiculos})

def create_view(request):
    if request.method == 'POST':
        form = VehiculoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vehículo creado correctamente.')
            return redirect('vehiclesapp:list')
    else:
        form = VehiculoForm()
    return render(request, 'vehiclesapp/create_view.html', {'form': form})

def update_view(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)
    if request.method == 'POST':
        form = VehiculoForm(request.POST, instance=vehiculo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vehículo actualizado.')
            return redirect('vehiclesapp:list')
    else:
        form = VehiculoForm(instance=vehiculo)
    return render(request, 'vehiclesapp/update_view.html', {'form': form, 'vehiculo': vehiculo})

def delete_view(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)
    if request.method == 'POST':
        vehiculo.delete()
        messages.success(request, 'Vehículo eliminado.')
        return redirect('vehiclesapp:list')
    return render(request, 'vehiclesapp/confirm_delete.html', {'vehiculo': vehiculo})
from django.shortcuts import render, redirect, get_object_or_404
from .models import Vehiculo
from .forms import VehiculoForm

# LISTAR
def lista_vehiculos(request):
    vehiculos = Vehiculo.objects.all()
    return render(request, "vehiclesapp/lista.html", {"vehiculos": vehiculos})

# CREAR
def crear_vehiculo(request):
    if request.method == "POST":
        form = VehiculoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista")
    else:
        form = VehiculoForm()

    return render(request, "vehiclesapp/form.html", {"form": form, "titulo": "Agregar vehículo"})

# EDITAR
def editar_vehiculo(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)

    if request.method == "POST":
        form = VehiculoForm(request.POST, instance=vehiculo)
        if form.is_valid():
            form.save()
            return redirect("lista")
    else:
        form = VehiculoForm(instance=vehiculo)

    return render(request, "vehiclesapp/form.html", {"form": form, "titulo": "Editar vehículo"})

# ELIMINAR
def eliminar_vehiculo(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    vehiculo.delete()
    return redirect("lista")
