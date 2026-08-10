from django.contrib import admin
from .models import Noticia, ImagenCarrusel, SistemaIntranet
# Esto habilita el modelo Noticia en el panel de control
admin.site.register(Noticia)
admin.site.register(ImagenCarrusel)
admin.site.register(SistemaIntranet)