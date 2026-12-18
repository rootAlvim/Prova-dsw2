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
    
class IntegranteForm(forms.ModelForm):
    class Meta:
        model = Integrante
        fields = ['nome', 'matricula']
class IntegranteFormSet(forms.BaseInlineFormSet):
    def clean(self):
        super().clean()
        if any(self.errors):
            return
        integrantes = [form for form in self.forms]
        if len(integrantes) < 1:
            raise forms.ValidationError("Necessita de pelomenos 1 intregrante.")

IntegranteFormSetFactory = forms.inlineformset_factory(
    Projeto,
    Integrante,
    form=IntegranteForm,
    formset=IntegranteFormSet,
    extra=2,
    can_delete=True
)
