from django.shortcuts import render, redirect
from ..models import Ingrediente
from ..forms import IngredienteForm

def ingrediente_list(request):
    ingredientes=Ingrediente.objects.all()
    context={
        'ingredientes':ingredientes
    }
    return render(request,'ingrediente_list.html',context=context)

# vista mostrar el detalle de un ingrediente
def ingrediente_detail(request,ingrediente_id):
    ingrediente=Ingrediente.objects.get(id=ingrediente_id)
    recetas= ingrediente.recetas.all()
    context={
        'ingrediente':ingrediente,
        'recetas':recetas,
    }
    return render(request,'ingrediente_detail.html',context=context)

# vista de cracion de ingrediente
def ingrediente_create(request):
    if request.method=='POST':
        form=IngredienteForm(request.POST)
        if form.is_valid():
            ingrediente=form.save()
            return redirect('ingrediente_list')
    else:
        form=IngredienteForm()
    context={
        'form':form,
    }
    return render(request,'ingrediente_create.html',context=context)
