from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache

from .forms import PeliculaForm
from .models import Pelicula


def es_administrador(user):
    return user.is_superuser or user.groups.filter(name='Administrador').exists()


@never_cache
@login_required
def guardar_pelicula(request):
    if not es_administrador(request.user):
        return redirect('inicio')

    if request.method == 'POST':
        form = PeliculaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Película guardada correctamente.')
            return redirect('app_cartelera:guardar_pelicula')
    else:
        form = PeliculaForm()

    return render(request, 'app_cartelera/guardar_pelicula.html', {'form': form})


@never_cache
@login_required
def ver_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'app_cartelera/ver_peliculas.html', {
        'peliculas': peliculas,
        'puede_guardar': es_administrador(request.user),
    })