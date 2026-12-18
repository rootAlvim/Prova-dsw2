from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, DeleteView, DetailView, UpdateView
from .models import Projeto
from .forms import ProjetoForm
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

    def get_success_url(self):
        return reverse_lazy("projetos:detalhe", kwargs={"pk": self.object.pk})
class ProjetoUpdateView(LoginRequiredMixin,UpdateView):
    model = Projeto
    template_name = "projetos/projeto_form.html"
    form_class = ProjetoForm
    def get_success_url(self):
        return reverse_lazy("projetos:detalhe", kwargs={"pk": self.object.pk})

class ProjetoDeleteView(LoginRequiredMixin,DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")





    
def index(request):
    projetos = Projeto.objects.all()
    return render(request, "projetos/index.html", {"projetos": projetos})


def detalhe(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projetos/projeto_detail.html", {"projeto": projeto})
