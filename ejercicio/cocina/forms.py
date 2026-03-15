from django import forms
from .models import Ingrediente, Receta

class IngredienteForm(forms.ModelForm):
    class Meta:
        model=Ingrediente
        fields=['nombre','unidad']
        widget={
            'ingredientes':forms.TextInput()
        }
        
class RecetaForm(forms.ModelForm):
    class Meta:
        model=Receta
        fields=['nombre', 'descripcion', 'tiempo_minutos','ingredientes']

       