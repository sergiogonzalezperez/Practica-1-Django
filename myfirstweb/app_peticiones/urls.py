from django.urls import path
from app_peticiones.views import index,Bienvenida,Acerca_de_mi
urlpatterns = [
    path('Inicio/', index),
    path('Bienvenida/', Bienvenida),
    path('Acerca_de_mi/', Acerca_de_mi),
  
]   
