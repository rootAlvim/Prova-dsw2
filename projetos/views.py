from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.db import transaction
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, DeleteView, DetailView, UpdateView
from .models import Projeto
from .forms import ProjetoForm, IntegranteFormSetFactory, IntegranteFormSet
class ProjetoListView(LoginRequiredMixin,ListView):
    model = Projeto
    context_object_name = "projetos"
    template_name = "projetos/index.html"

class ProjetoDetailView(LoginRequiredMixin,DetailView):
    model = Projeto
    context_object_name = "projeto"
    template_name = "projetos/projeto_detail.html"

class ProjetoCreateView(LoginRequiredMixin,CreateView):
    model = Projeto
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm
    form_set = IntegranteFormSetFactory
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['integrantes'] = self.form_set(self.request.POST)
        else:
            context['integrantes'] = self.form_set()
        return context
    # def form_valid(self, form):
    #     form.instance.autor = self.request.user
    #     with transaction.atomic():      
    #         self.object = form.save()
    #         integrantes = self.form_set(self.request.POST, instance=self.object)
    #         if integrantes.is_valid():
    #             integrantes.save()
    #         else:
    #             return self.form_invalid(form)
                      

    def get_success_url(self):
        return reverse_lazy("projetos:detalhe", kwargs={"pk": self.object.pk})
class ProjetoUpdateView(LoginRequiredMixin,UpdateView):
    model = Projeto
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm
    form_set = IntegranteFormSetFactory
    
    def get_success_url(self):
        return reverse_lazy("projetos:detalhe", kwargs={"pk": self.object.pk})

class ProjetoDeleteView(LoginRequiredMixin,DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")

#REQUISITO o autor do projeto  deve ser preenchido automaticamente com o usuario logado no momento do cadastro do projeto, e não deve ser exibido no formulario de cadastro do projeto.
