from django.shortcuts import render, get_object_or_404
from .models import Produto, Categoria

# PÁGINA INICIAL - Lista todos os produtos
def lista_produtos(request):
    # Busca todos os produtos disponíveis
    produtos = Produto.objects.filter(disponivel=True)
    categorias = Categoria.objects.all()
    
    # "Empacota" tudo e manda para a página
    context = {
        'produtos': produtos,
        'categorias': categorias,
    }
    
    return render(request, 'produtos/lista.html', context)

# PÁGINA DE UM PRODUTO ESPECÍFICO
def detalhe_produto(request, slug):
    # Busca um produto específico pelo slug
    produto = get_object_or_404(Produto, slug=slug, disponivel=True)
    
    context = {
        'produto': produto,
    }
    
    return render(request, 'produtos/detalhe.html', context)

# PÁGINA DE UMA CATEGORIA
def produtos_categoria(request, slug):
    # Busca uma categoria específica
    categoria = get_object_or_404(Categoria, slug=slug)
    # Busca produtos dessa categoria
    produtos = Produto.objects.filter(categoria=categoria, disponivel=True)
    
    context = {
        'categoria': categoria,
        'produtos': produtos,
    }
    
    return render(request, 'produtos/categoria.html', context)