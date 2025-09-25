from django.db import models
from django.contrib.auth.models import User
from produtos.models import Produto

# CARRINHO DE CADA CLIENTE
class Carrinho(models.Model):
    # De quem é esse carrinho (pode ser None se não estiver logado)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    
    # ID único para carrinho de visitantes (sem login)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    
    # Quando foi criado
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        if self.usuario:
            return f'Carrinho de {self.usuario.username}'
        else:
            return f'Carrinho visitante ({self.session_key})'
    
    def get_total_preco(self):
        # Soma o preço de todos os itens
        total = sum(item.get_custo() for item in self.itens.all())
        return total
    
    def get_total_itens(self):
        # Conta quantos itens têm no carrinho
        return sum(item.quantidade for item in self.itens.all())

# ITENS DENTRO DO CARRINHO
class ItemCarrinho(models.Model):
    # A qual carrinho pertence
    carrinho = models.ForeignKey(Carrinho, related_name='itens', on_delete=models.CASCADE)
    
    # Qual produto está no carrinho
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    
    # Quantos deste produto
    quantidade = models.PositiveIntegerField(default=1)
    
    # Quando foi adicionado
    adicionado_em = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        # Não pode ter o mesmo produto duplicado no mesmo carrinho
        unique_together = ['carrinho', 'produto']
    
    def __str__(self):
        return f'{self.quantidade} x {self.produto.nome}'
    
    def get_custo(self):
        # Preço total deste item (quantidade x preço unitário)
        return self.produto.preco * self.quantidade