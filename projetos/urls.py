from django.urls import path
from .views import *
from . import views

app_name = "projetos"

urlpatterns = [
    path("",ProjetoListView.as_view(), name="index"),
    path("<int:pk>/",ProjetoDetailView.as_view(), name="detalhe"),
    path("novo/", ProjetoCreateView.as_view() , name="criar"),
    path("<int:pk>/editar", ProjetoUpdateView.as_view(),name="editar"),
    path("<int:pk>/excluir",ProjetoDeleteView.as_view() , name="excluir"),
]