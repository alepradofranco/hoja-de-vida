from django.shortcuts import render
from .models import PerfilProfesional

def hoja_de_vida_view(request):
    perfil = PerfilProfesional.objects.first()
    return render(request, 'hoja.html', {'perfil': perfil})