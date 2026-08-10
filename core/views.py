from django.shortcuts import render
from .models import Noticia, ImagenCarrusel, SistemaIntranet

def home(request):
    noticias = Noticia.objects.all()
    destacada = Noticia.objects.filter(es_destacada=True).first()
    carrusel = ImagenCarrusel.objects.filter(activo=True) # Traemos las fotos activas
    return render(request, 'core/home.html', {
        'noticias': noticias, 
        'destacada': destacada,
        'carrusel': carrusel,
        })

# AGREGA ESTA NUEVA FUNCIÓN:
def quienes_somos(request):
    return render(request, 'core/quienes_somos.html')

def intranet(request):
    sistemas = SistemaIntranet.objects.all() # Traemos todos los sistemas creados en el admin
    return render(request, 'core/intranet.html', {'sistemas': sistemas})

def servicios(request):
    return render(request, 'core/servicios.html')

def noticias(request):
    # Traemos todas las noticias de la base de datos
    # Como definimos ordering = ['-fecha_creacion'] en models.py, 
    # ya vienen ordenadas de la más nueva a la más vieja.
    lista_noticias = Noticia.objects.all()
    return render(request, 'core/noticias.html', {'noticias': lista_noticias})

def contacto(request):
    return render(request, 'core/contacto.html')

