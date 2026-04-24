from django.views.generic import CreateView, UpdateView, DeleteView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from django.urls import reverse_lazy

from .models import Cliente, Aparelho, OrdemServico

# ================= CLIENTE =================
class ClienteCreate(CreateView):
    model = Cliente
    fields = ['telefone', 'nome']
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('cliente-list')
    extra_context = {'titulo': 'Cadastro de Cliente', 'botao': 'Criar Cliente'}

class ClienteUpdate(UpdateView):
    model = Cliente
    fields = ['telefone', 'nome']
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('cliente-list')
    extra_context = {'titulo': 'Editar dados do Cliente', 'botao': 'Atualizar Cliente'}

class ClienteDelete(DeleteView):
    model = Cliente
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('cliente-list')
    extra_context = {'titulo': 'Excluir Cliente', 'botao': 'Sim, excluir!'}

class ClienteList(ListView):
    model = Cliente
    template_name = 'servicos/list/cliente.html'
    paginate_by = 20

class ClienteDetail(DetailView):
    model = Cliente
    template_name = 'servicos/detail/cliente.html'

# ================= APARELHO =================
class AparelhoCreate(CreateView):
    model = Aparelho
    fields = ['marca', 'modelo', 'observacao']
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('aparelho-list')
    extra_context = {'titulo': 'Cadastro de Aparelho', 'botao': 'Criar Aparelho'}

class AparelhoUpdate(UpdateView):
    model = Aparelho
    fields = ['marca', 'modelo', 'observacao']
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('aparelho-list')
    extra_context = {'titulo': 'Editar dados do Aparelho', 'botao': 'Atualizar Aparelho'}

class AparelhoDelete(DeleteView):
    model = Aparelho
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('aparelho-list')
    extra_context = {'titulo': 'Excluir Aparelho', 'botao': 'Sim, excluir!'}

class AparelhoList(ListView):
    model = Aparelho
    template_name = 'servicos/list/aparelho.html'
    paginate_by = 20

class AparelhoDetail(DetailView):
    model = Aparelho
    template_name = 'servicos/detail/aparelho.html'

# ================= ORDEM DE SERVIÇO =================
class OrdemServicoCreate(CreateView):
    model = OrdemServico
    fields = ['numero_os', 'cliente', 'aparelho', 'descricao_problema', 'status', 'valor_total', 'cadastrado_por']
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('os-list')
    extra_context = {'titulo': 'Cadastro de Ordem de Serviço', 'botao': 'Criar OS'}

class OrdemServicoUpdate(UpdateView):
    model = OrdemServico
    fields = ['numero_os', 'cliente', 'aparelho', 'descricao_problema', 'status', 'valor_total', 'cadastrado_por']
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('os-list')
    extra_context = {'titulo': 'Editar dados da OS', 'botao': 'Atualizar OS'}

class OrdemServicoDelete(DeleteView):
    model = OrdemServico
    template_name = 'servicos/form.html'
    success_url = reverse_lazy('os-list')
    extra_context = {'titulo': 'Excluir OS', 'botao': 'Sim, excluir!'}

class OrdemServicoList(ListView):
    model = OrdemServico
    template_name = 'servicos/list/os.html'
    paginate_by = 20

class OrdemServicoDetail(DetailView):
    model = OrdemServico
    template_name = 'servicos/detail/os.html'