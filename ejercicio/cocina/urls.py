from django.urls import path
from . import views
from .views import ingrediente, receta, site

urlpatterns = [
    path('', site.index, name='index'),
    
    path('ingrediente_list/', ingrediente.ingrediente_list, name='ingrediente_list'),     
    path('ingrediente_detail/<int:ingrediente_id>/', ingrediente.ingrediente_detail, name='ingrediente_detail'),  
    path('ingrediente_create/', ingrediente.ingrediente_create, name='ingrediente_create'),
    path('receta_list/', receta.receta_list, name='receta_list'),
    path('receta_create/', receta.receta_create, name='receta_create'),
]

