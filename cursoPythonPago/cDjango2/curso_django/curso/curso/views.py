from django.http import HttpResponse

def bienvenida(request):
    return HttpResponse("Hola, bienvenido al curso Django")

def despedida(request):
    return HttpResponse("Hola, Hasta luego, espero verte pronto")

def nombre(request, nom):
    saludo="Bienvenido al curso de django " + nom
    return HttpResponse(saludo)

def datos(request, nom, ap, edad):
    saludo="Bienvenido al curso de django " + nom + " " + ap + " " + str(edad)
    return HttpResponse(saludo)