from django.db import models
from django.contrib.auth.models import User
from produtos.models import Produto

# PEDIDO DO CLIENTE
class Pedido(models.Model):
    STATUS_CHOICES = [
        ('pendente', '⏳ Pendente'),
        ('confirmado', '✅ Confirmado'),
        ('preparando', '📦 Preparando'),
        ('enviado', '🚚 Enviado'),
        ('entregue', '🏠 Entregue'),
        ('cancelado', '❌ Cancelado'),
    ]
    
    # Informações do cliente
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pedidos')
    
    # Dados de entrega
    nome_completo = models.CharField(max_length=100, verbose_name="Nome Completo")
    email = models.EmailField(verbose_name="Email")
    telefone = models.CharField(max_length=20, verbose_name="Telefone")
    endereco = models.CharField(max_length=200, verbose_name="Endereço")
    cidade = models.CharField(max_length=100, verbose_name="Cidade")
    cep = models.CharField(max_length=10, verbose_name="CEP")
    
    # Status e datas
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    # Valores
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        ordering = ['-criado_em']
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
    
    def __str__(self):
        return f'Pedido #{self.id} - {self.usuario.username}'
    
    def get_status_display_emoji(self):
        status_dict = dict(self.STATUS_CHOICES)
        return status_dict.get(self.status, self.status)

    pagamento_confirmado = models.BooleanField(default=False)
# ITENS DO PEDIDO
class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='itens', on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    
    # Salvamos os dados do produto na hora da compra
    nome_produto = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.PositiveIntegerField()
    
    def __str__(self):
        return f'{self.quantidade} x {self.nome_produto}'
    
    def get_custo(self):
        return self.preco * self.quantidade
    
# ADICIONE ESSAS CLASSES NO FINAL DO ARQUIVO pedidos/models.py

class Pagamento(models.Model):
    METODO_PAGAMENTO_CHOICES = [
        ('pix', '💰 PIX'),
        ('cartao_credito', '💳 Cartão de Crédito'),
        ('cartao_debito', '💸 Cartão de Débito'),
        ('boleto', '📄 Boleto Bancário'),
    ]
    
    STATUS_PAGAMENTO_CHOICES = [
        ('pendente', '⏳ Pendente'),
        ('processando', '🔄 Processando'),
        ('aprovado', '✅ Aprovado'),
        ('recusado', '❌ Recusado'),
        ('cancelado', '🚫 Cancelado'),
    ]
    
    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name='pagamento')
    metodo = models.CharField(max_length=20, choices=METODO_PAGAMENTO_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_PAGAMENTO_CHOICES, default='pendente')
    
    # Valor do pagamento
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Dados específicos do pagamento
    codigo_transacao = models.CharField(max_length=100, unique=True)
    
    # Para PIX
    chave_pix = models.CharField(max_length=100, blank=True, null=True)
    qr_code = models.TextField(blank=True, null=True)  # Código QR em texto
    
    # Para Cartão
    numero_cartao_mascarado = models.CharField(max_length=20, blank=True, null=True)  # Ex: **** **** **** 1234
    nome_portador = models.CharField(max_length=100, blank=True, null=True)
    
    # Para Boleto
    codigo_barras = models.CharField(max_length=100, blank=True, null=True)
    linha_digitavel = models.CharField(max_length=100, blank=True, null=True)
    data_vencimento = models.DateField(blank=True, null=True)
    
    # Datas
    criado_em = models.DateTimeField(auto_now_add=True)
    processado_em = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Pagamento'
        verbose_name_plural = 'Pagamentos'
    
    def __str__(self):
        return f'Pagamento {self.get_metodo_display()} - Pedido #{self.pedido.id}'
    
    def get_status_display_emoji(self):
        status_dict = dict(self.STATUS_PAGAMENTO_CHOICES)
        return status_dict.get(self.status, self.status)