from django import forms
from .models import Pelicula


class PeliculaForm(forms.ModelForm):
    class Meta:
        model = Pelicula
        fields = ['titulo', 'imagen']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control form-control-dark',
                'placeholder': 'Título de la película',
            }),
            'imagen': forms.ClearableFileInput(attrs={
                'class': 'form-control form-control-dark',
                'accept': 'image/*',
            }),
        }

    def clean_imagen(self):
        imagen = self.cleaned_data['imagen']
        if imagen.size > 2 * 1024 * 1024:
            raise forms.ValidationError('La imagen no puede superar 2 MB.')
        return imagen