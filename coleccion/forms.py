from django import forms
from .models import Pieza


class PiezaForm(forms.ModelForm):
    class Meta:
        model = Pieza
        fields = [
            'nombre',
            'tipo',
            'serie',
            'foto',
            'precio_compra',
            'precio_objetivo',
            'fecha_compra',
            'estado',
        ]
        widgets = {
            'fecha_compra': forms.DateInput(attrs={'type': 'date'}),
        }
