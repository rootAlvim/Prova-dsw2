from django import forms
from django.forms import ModelForm

from .models import Integrante, Projeto

class ProjetoForm(ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo','resumo','area','orientador','coorientador','banner']

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo']
        if titulo.isupper():
            self.add_error(
                "titulo", "O titulo não pode ser escrito todo em letras maiusculas."
            )
        return titulo

