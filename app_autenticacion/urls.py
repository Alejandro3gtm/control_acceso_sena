# Alejandro Pulistar - Programador

from django.urls import path
from . import views

urlpatterns = [
    path('', views.autenticacion, name='home'),
    path('autenticacion/', views.autenticacion, name='autenticacion'),
    path('autenticacion/salir/', views.cerrar_sesion, name='cerrar_sesion'),
    path('inicio/', views.inicio, name='inicio'),
    path('panel-administrador/', views.panel_admin_app, name='panel_admin_app'),
    path('panel-vendedor/', views.panel_vendedor, name='panel_vendedor'),
    path('panel-cliente/', views.panel_cliente, name='panel_cliente'),
    path('usuarios-protegidos/', views.vista_con_permiso, name='vista_con_permiso'),
]