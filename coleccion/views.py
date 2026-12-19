from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q, Sum
from .models import Pieza
from .forms import PiezaForm


def lista_piezas(request):
    piezas = Pieza.objects.all()

    # Leer parámetros de búsqueda y filtros desde la URL (GET)
    busqueda = request.GET.get('q', '').strip()
    tipo = request.GET.get('tipo', '')
    estado = request.GET.get('estado', '')

    if busqueda:
        piezas = piezas.filter(
            Q(nombre__icontains=busqueda) | Q(serie__icontains=busqueda)
        )
    if tipo:
        piezas = piezas.filter(tipo=tipo)
    if estado:
        piezas = piezas.filter(estado=estado)

    # Resumen general (calculado directamente en la base de datos)
    en_coleccion = Pieza.objects.filter(estado='coleccion')
    total_coleccion = en_coleccion.count()
    valor_total = en_coleccion.aggregate(total=Sum('precio_compra'))['total'] or 0
    total_wishlist = Pieza.objects.filter(estado='wishlist').count()

    contexto = {
        'piezas': piezas,
        'busqueda': busqueda,
        'tipo_seleccionado': tipo,
        'estado_seleccionado': estado,
        'total_coleccion': total_coleccion,
        'valor_total': valor_total,
        'total_wishlist': total_wishlist,
    }
    return render(request, 'coleccion/lista_piezas.html', contexto)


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
