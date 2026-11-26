# Alejandro Pulistar - Programador

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User
from django.core.serializers import python
from django.shortcuts import redirect, render


def autenticacion(request):
    if request.method == 'POST':
        usuario = request.POST.get('username')
        password = request.POST.get('password')

        if usuario and password:
            user = authenticate(request, username=usuario, password=password)
            if user is not None:
                login(request, user)

                if user.groups.filter(name='Administrador').exists():
                    return redirect('panel_admin_app')
                if user.groups.filter(name='Vendedor').exists():
                    return redirect('panel_vendedor')
                if user.groups.filter(name='Cliente').exists():
                    return redirect('panel_cliente')

                return redirect('inicio')

            messages.error(request, 'Credenciales inválidas. Intenta de nuevo.')
        else:
            messages.warning(request, 'Debes ingresar usuario y contraseña.')

    return render(request, 'app_autenticacion/autenticacion.html')


def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')


@login_required
def inicio(request):
    return render(request, 'app_autenticacion/inicio.html')


@login_required
def panel_admin_app(request):
    if not request.user.groups.filter(name='Administrador').exists() and not request.user.is_superuser:
        return redirect('inicio')
    return render(request, 'app_autenticacion/panel_rol.html', {
        'titulo': 'Dashboard Administrador',
        'descripcion': 'Acceso exclusivo para el grupo Administrador.',
    })


@login_required
def panel_vendedor(request):
    if not request.user.groups.filter(name='Vendedor').exists() and not request.user.is_superuser:
        return redirect('inicio')
    return render(request, 'app_autenticacion/panel_rol.html', {
        'titulo': 'Dashboard Vendedor',
        'descripcion': 'Acceso exclusivo para el grupo Vendedor.',
    })


@login_required
def panel_cliente(request):
    if not request.user.groups.filter(name='Cliente').exists() and not request.user.is_superuser:
        return redirect('inicio')
    return render(request, 'app_autenticacion/panel_rol.html', {
        'titulo': 'Dashboard Cliente',
        'descripcion': 'Acceso exclusivo para el grupo Cliente.',
    })


@login_required
@permission_required('auth.view_user', raise_exception=True)
def vista_con_permiso(request):
    usuarios = User.objects.all()
    return render(request, 'app_autenticacion/usuarios_permitidos.html', {'usuarios': usuarios})
    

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