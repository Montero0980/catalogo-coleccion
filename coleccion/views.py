from django.shortcuts import render, get_object_or_404, redirect
from .models import Pieza
from .forms import PiezaForm


def lista_piezas(request):
    piezas = Pieza.objects.all()
    return render(request, 'coleccion/lista_piezas.html', {'piezas': piezas})


def detalle_pieza(request, pk):
    pieza = get_object_or_404(Pieza, pk=pk)
    return render(request, 'coleccion/detalle_pieza.html', {'pieza': pieza})


def crear_pieza(request):
    if request.method == 'POST':
        form = PiezaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_piezas')
    else:
        form = PiezaForm()
    return render(request, 'coleccion/formulario_pieza.html', {'form': form, 'titulo': 'Agregar pieza'})


def editar_pieza(request, pk):
    pieza = get_object_or_404(Pieza, pk=pk)
    if request.method == 'POST':
        form = PiezaForm(request.POST, request.FILES, instance=pieza)
        if form.is_valid():
            form.save()
            return redirect('detalle_pieza', pk=pieza.pk)
    else:
        form = PiezaForm(instance=pieza)
    return render(request, 'coleccion/formulario_pieza.html', {'form': form, 'titulo': 'Editar pieza'})


def eliminar_pieza(request, pk):
    pieza = get_object_or_404(Pieza, pk=pk)
    if request.method == 'POST':
        pieza.delete()
        return redirect('lista_piezas')
    return render(request, 'coleccion/confirmar_eliminar.html', {'pieza': pieza})
