# -*- coding: utf-8 -*-
# Alejandro Pulistar - Programador

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache


@never_cache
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

@never_cache
def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')


@never_cache
@login_required
def inicio(request):
    return render(request, 'app_autenticacion/inicio.html')


@never_cache
@login_required
def panel_admin_app(request):
    if not request.user.groups.filter(name='Administrador').exists() and not request.user.is_superuser:
        return redirect('inicio')
    return render(request, 'app_autenticacion/panel_rol.html', {
        'titulo': 'Dashboard Administrador',
        'descripcion': 'Acceso exclusivo para el grupo Administrador.',
    })


@never_cache
@login_required
def panel_vendedor(request):
    if not request.user.groups.filter(name='Vendedor').exists() and not request.user.is_superuser:
        return redirect('inicio')
    return render(request, 'app_autenticacion/panel_rol.html', {
        'titulo': 'Dashboard Vendedor',
        'descripcion': 'Acceso exclusivo para el grupo Vendedor.',
    })


@never_cache
@login_required
def panel_cliente(request):
    if not request.user.groups.filter(name='Cliente').exists() and not request.user.is_superuser:
        return redirect('inicio')
    return render(request, 'app_autenticacion/panel_rol.html', {
        'titulo': 'Dashboard Cliente',
        'descripcion': 'Acceso exclusivo para el grupo Cliente.',
    })


@never_cache
@login_required
@permission_required('auth.view_user', raise_exception=True)
def vista_con_permiso(request):
    usuarios = User.objects.all()
    return render(request, 'app_autenticacion/usuarios_permitidos.html', {'usuarios': usuarios})