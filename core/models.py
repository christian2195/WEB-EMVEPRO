from django.db import models

class Noticia(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título de la noticia")
    resumen = models.TextField(verbose_name="Contenido o Resumen")
    imagen = models.ImageField(upload_to='noticias/', verbose_name="Imagen de la noticia", blank=True, null=True)
    es_destacada = models.BooleanField(default=False, verbose_name="¿Es la noticia destacada?")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Noticia"
        verbose_name_plural = "Noticias"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo

class ImagenCarrusel(models.Model):
    titulo = models.CharField(max_length=100, blank=True)
    imagen = models.ImageField(upload_to='carrusel/')
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Imagen del Carrusel"
        verbose_name_plural = "Imágenes del Carrusel"

# NUEVO MODELO PARA LOS SISTEMAS DE LA INTRANET
class SistemaIntranet(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Sistema")
    descripcion = models.TextField(verbose_name="Descripción corta")
    url = models.URLField(verbose_name="Enlace de acceso (URL)")
    icono = models.CharField(max_length=50, default="bi-display", verbose_name="Clase del ícono (Bootstrap Icons)", blank=True)
    imagen = models.ImageField(upload_to='intranet/', verbose_name="Imagen del Sistema (Opcional)", blank=True, null=True) # <-- Nuevo campo para la imagen
    estado = models.CharField(max_length=20, default="Operativo", verbose_name="Estado del Sistema")
    orden = models.PositiveIntegerField(default=0, verbose_name="Orden de aparición")

    class Meta:
        verbose_name = "Sistema de Intranet"
        verbose_name_plural = "Sistemas de Intranet"
        ordering = ['orden']

    def __str__(self):
        return self.nombre