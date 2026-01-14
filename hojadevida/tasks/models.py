from django.db import models
from django.contrib.auth.models import User


class PerfilProfesional(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    biografia = models.TextField()
    ciudad = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"


class Educacion(models.Model):
    perfil = models.ForeignKey(PerfilProfesional, on_delete=models.CASCADE, related_name="educacion")
    institucion = models.CharField(max_length=150)
    titulo_obtenido = models.CharField(max_length=150)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.titulo_obtenido


class Lenguaje(models.Model):
    nombre = models.CharField(max_length=50)
    porcentaje_dominio = models.PositiveIntegerField(help_text="Valor entre 0 y 100")

    def __str__(self):
        return self.nombre


class Portafolio(models.Model):
    perfil = models.ForeignKey(PerfilProfesional, on_delete=models.CASCADE, related_name="portafolio")
    nombre_proyecto = models.CharField(max_length=200)
    descripcion_corta = models.CharField(max_length=300)
    repositorio = models.URLField(blank=True)
    imagen_destacada = models.ImageField(upload_to='portafolio/', blank=True)
    publicado = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_proyecto