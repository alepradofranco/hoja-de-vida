from django.urls import path
from .views import hoja_de_vida_view

urlpatterns = [
    path('', hoja_de_vida_view, name='hoja'),
]