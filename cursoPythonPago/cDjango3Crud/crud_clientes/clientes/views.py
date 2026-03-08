#Contiene la logica de los controladores

from django.shortcuts import render
from django.http import HttpResponse
from .models import Clientes
from .forms import ClientesForm

# Create your views here.
def inicio(request):
    return render(request,'paginas_base/inicio.html')

def nosotros(request):
    return render(request,'paginas_base/nosotros.html')

def lista(request):
    return render(request,'Crud/listado.html')