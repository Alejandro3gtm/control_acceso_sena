from django.db import models


class Pelicula(models.Model):
    titulo = models.CharField(max_length=150)
    imagen = models.ImageField(upload_to='peliculas/')
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creada_en']
        verbose_name = 'película'
        verbose_name_plural = 'películas'

    def __str__(self):
        return self.titulo