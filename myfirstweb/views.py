from django.http import HttpResponse
def index(request):
    return HttpResponse("<h1> Hola Mundo </h1>")
def Bienvenida(request):
    return HttpResponse("<p style='font-size: 32px; color: red;'>Bienvenido Sergio, estás aprendiendo Django para apps web</p>")
def Texto(request):
    return HttpResponse("<p style='font-size: 48px; color: blue;'>Estas son lineas de HTML Básicas</p>")
from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def index(request):
    return HttpResponse("<h1> Hola Mundo </h1>")
def Bienvenida(request):
    return HttpResponse("<p style='font-size: 32px; color: red;'>Bienvenido Sergio, estás aprendiendo Django para apps web</p>")

def Acerca_de_mi(request):
    datos={
        'Nombre':'Sergio',
        'Apellido':'González',
        'Edad':47,
        'Trabajo':'Cbtis',
          }
    info = f"<h1>Acerca de mí</h1><p>Nombre: {datos['Nombre']}</p><p>Apellido: {datos['Apellido']}</p><p>Edad: {datos['Edad']}</p><p>Trabajo: {datos['Trabajo']}</p>"
    return HttpResponse(info)