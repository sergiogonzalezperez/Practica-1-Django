from django.http import HttpResponse
def index(request):
    return HttpResponse("<h1> Hola Mundo </h1>")
def Bienvenida(request):
    return HttpResponse("<p style='font-size: 32px; color: red;'>Bienvenido Sergio, estás aprendiendo Django para apps web</p>")
def Texto(request):
    return HttpResponse("<p style='font-size: 48px; color: blue;'>Estas son lineas de HTML Básicas</p>")
