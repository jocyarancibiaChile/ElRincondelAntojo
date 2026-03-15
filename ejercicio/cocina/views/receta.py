from django.shortcuts import render, redirect
from ..models import Receta
from ..forms import RecetaForm

# vista lista de recetas
def receta_list(request):
    recetas=Receta.objects.all()
    context={
        'recetas':recetas,
    }
    return render(request,'receta_list.html',context=context)

# vista de creacion de recetas
def receta_create(request):
    if request.method=='POST':
        form=RecetaForm(request.POST)
        print("POST data:", request.POST)        # ← agrega esto
        print("Form valid:", form.is_valid())     # ← agrega esto
        print("Form errors:", form.errors)  
        if form.is_valid():
            form.save()
            return redirect('receta_list')
    else:
        form=RecetaForm()
    context={
        'form':form,
    }
    return render(request,'receta_create.html',context=context)

