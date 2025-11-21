from django.db import models

class usuarios(models.Model):
    nombre = models.CharField(max_length=30, verbose_name="Nombre")
    apellidos = models.CharField(max_length=50, verbose_name="Apellidos")
    nombre_usuario = models.CharField(max_length=20, verbose_name="Nombre Usuario")
    clave = models.CharField(max_length=20, verbose_name="Clave Usuario")
