from django.db import models

# CATEGORIA DOS PRODUTOS 
class Categoria(models.Model):
    # Nome da categoria 
    nome = models.CharField(max_length=100)
    
    # Slug é o nome "limpo" para URLs 
    slug = models.SlugField(unique=True)
    
    # Descrição da categoria 
    descricao = models.TextField(blank=True)
    
    # Quando foi criada
    criado_em = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        # O que aparece quando mostramos a categoria
        return self.nome
    
    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ['nome']  # Ordena por nome


# PRODUTOS DA NOSSA LOJA
class Produto(models.Model):
    # A qual categoria pertence (relacionamento)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='produtos')
    
    # Informações básicas
    nome = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    descricao = models.TextField()
    
    # Preço (até 99999999,99)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Foto do produto
    imagem = models.ImageField(upload_to='produtos/')
    
    # Quantos temos no estoque
    estoque = models.PositiveIntegerField()
    
    # Está disponível para venda?
    disponivel = models.BooleanField(default=True)
    
    # Datas
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ['-criado_em']  # Mais novos primeiro