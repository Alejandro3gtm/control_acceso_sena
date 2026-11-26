# -*- coding: utf-8 -*-
# Alejandro Pulistar - Programador

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponse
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
    return HttpResponse(
        f'<h1>Bienvenido, {request.user.username}</h1>'
        f'<p>Sesión activa. <a href="/autenticacion/salir/">Cerrar sesión</a></p>'
    )


@login_required
@permission_required('auth.view_user', raise_exception=True)
def vista_con_permiso(request):
    return HttpResponse('<h1>Acceso concedido: tienes permiso para ver usuarios.</h1>')

