# Alejandro Pulistar - Programador

from django.urls import path
from . import views

urlpatterns = [
    path('autenticacion/', views.autenticacion, name='autenticacion'),
    path('autenticacion/salir/', views.cerrar_sesion, name='cerrar_sesion'),
    path('inicio/', views.inicio, name='inicio'),
    path('usuarios-protegidos/', views.vista_con_permiso, name='vista_con_permiso'),
]