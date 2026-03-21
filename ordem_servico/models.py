from django.db import models

# Create your models here.
from django.db import models

class Cliente(models.Model):
    # Usando o telefone como chave primária
    telefone = models.CharField(max_length=15, primary_key=True, verbose_name="Telefone/ID")
    nome = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nome} ({self.telefone})"


class Aparelho(models.Model):
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    observacao = models.TextField(blank=True, null=True, verbose_name="Observações")

    def __str__(self):
        return f"{self.marca} {self.modelo}"


class OrdemServico(models.Model):
    STATUS_CHOICES = [
        ('DIAGNOSTICO', 'Entrada / Diagnóstico'),
        ('AGUARDANDO', 'Aguardando Peças'),
        ('MANUTENCAO', 'Em Manutenção'),
        ('TESTES', 'Testes Finais'),
        ('PRONTO', 'Pronto para Retirada'),
    ]

    numero_os = models.CharField(max_length=10, unique=True, verbose_name="Nº da Ordem de Serviço")
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    aparelho = models.ForeignKey(Aparelho, on_delete=models.CASCADE)
    descricao_problema = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='DIAGNOSTICO')
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    data_entrada = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"OS {self.numero_os} - {self.aparelho}"

