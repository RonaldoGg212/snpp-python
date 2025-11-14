import datetime
from django.template import loader
from django.http import HttpResponse
from django.shortcuts import render
from django.http import JsonResponse


lista = [45,30,200,56,87,45,96]
PRODUCTOS = ["manzana", "pera", "naranja", "plátano", "uva"]

def producto_existe(nombre):
    """
    Verifica si un producto existe en la lista.
    """
    return nombre.lower() in [p.lower() for p in PRODUCTOS]

def verificar_producto(request, nombre):
    """
    Vista que responde si el producto existe o no.
    """
    existe = producto_existe(nombre)
    return JsonResponse({
        "producto": nombre,
        "existe": existe
    })

def consultar(request,num):
    if num in lista :
        mensaje = "El No. existe en la lista"
    else:
       mensaje = "El No. no existe en la lista"
       
    return HttpResponse(mensaje)

def fecha_hora(request):
    now = datetime.datetime.now()
    html = "<h1>Hoy es %s.</h1>" % now
    return HttpResponse(html)

def plantilla_index(request):
    #cargador de plantilla> loader
    plantilla = loader.get_template('index.html')
    documento = plantilla.render()
    return HttpResponse(documento)

def plantilla_login(request):
    return render(request,'login.html')


def saludar(request):
    return HttpResponse("hola")