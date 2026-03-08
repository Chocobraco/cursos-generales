#La he creado yo. Define las urls especificas de la app.

from django.urls import path
from . import views
from django.conf import settings
from django.contrib.staticfiles.urls import static

urlpatterns=[
    path('', views.inicio, name='inicio'),
    path('nosotros', views.nosotros, name='nosotros'),
    path('clientes/listado', views.lista, name='lista'),
]

