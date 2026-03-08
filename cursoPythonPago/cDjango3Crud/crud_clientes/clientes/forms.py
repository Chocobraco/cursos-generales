#Define formularios basados en mis modelos
#Esta carpeta es creada por mi

from socket import fromshare
from django import forms 
from .models import Clientes

class ClientesForm(forms.ModelForm):
    class Meta:
        model=Clientes
        fields='__all__'