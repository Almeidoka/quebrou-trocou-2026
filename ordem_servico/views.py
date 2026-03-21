from django.views.generic import CreateView
#from django.shortcuts import render
from django.urls
# Create your views here.


from .models import Cliente, Aparelho, OrdemServico

class ClienteCreate(CreateView):
    model = Cliente
    fields = ["nome"]
    template_name = "cliente/form.html",
    success_url = reverse_lazy ('index'),
    extra_context={
        "titulo": "Cadastro do Cliente",
        "botao": "Cadastrar Cliente"
    }