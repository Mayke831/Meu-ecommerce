from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from produtos.models import Produto
from .models import Carrinho, ItemCarrinho

def get_or_create_carrinho(request):
    """Pega o carrinho do usuário ou cria um novo"""
    if request.user.is_authenticated:
        # Se estiver logado, usa o usuário
        carrinho, created = Carrinho.objects.get_or_create(usuario=request.user)
    else:
        # Se não estiver logado, usa a sessão
        if not request.session.session_key:
            request.session.create()
        
        carrinho, created = Carrinho.objects.get_or_create(
            session_key=request.session.session_key
        )
    
    return carrinho

def ver_carrinho(request):
    """Mostra o carrinho do usuário"""
    carrinho = get_or_create_carrinho(request)
    
    context = {
        'carrinho': carrinho,
    }
    
    return render(request, 'carrinho/ver_carrinho.html', context)

def adicionar_ao_carrinho(request, produto_id):
    """Adiciona um produto ao carrinho"""
    produto = get_object_or_404(Produto, id=produto_id, disponivel=True)
    carrinho = get_or_create_carrinho(request)
    
    # Verifica se tem estoque
    if produto.estoque <= 0:
        messages.error(request, 'Produto sem estoque!')
        return redirect('produtos:detalhe', slug=produto.slug)
    
    # Tenta pegar o item se já existir no carrinho
    item_carrinho, created = ItemCarrinho.objects.get_or_create(
        carrinho=carrinho,
        produto=produto,
        defaults={'quantidade': 1}
    )
    
    if not created:
        # Se já existir, aumenta a quantidade
        if item_carrinho.quantidade < produto.estoque:
            item_carrinho.quantidade += 1
            item_carrinho.save()
            messages.success(request, f'{produto.nome} adicionado ao carrinho!')
        else:
            messages.error(request, 'Quantidade máxima no estoque atingida!')
    else:
        messages.success(request, f'{produto.nome} adicionado ao carrinho!')
    
    return redirect('carrinho:ver')

def remover_do_carrinho(request, item_id):
    """Remove um item do carrinho"""
    carrinho = get_or_create_carrinho(request)
    item = get_object_or_404(ItemCarrinho, id=item_id, carrinho=carrinho)
    
    produto_nome = item.produto.nome
    item.delete()
    
    messages.success(request, f'{produto_nome} removido do carrinho!')
    return redirect('carrinho:ver')

def atualizar_quantidade(request, item_id):
    """Atualiza a quantidade de um item no carrinho"""
    if request.method == 'POST':
        carrinho = get_or_create_carrinho(request)
        item = get_object_or_404(ItemCarrinho, id=item_id, carrinho=carrinho)
        
        nova_quantidade = int(request.POST.get('quantidade', 1))
        
        if nova_quantidade <= 0:
            item.delete()
            messages.success(request, f'{item.produto.nome} removido do carrinho!')
        elif nova_quantidade <= item.produto.estoque:
            item.quantidade = nova_quantidade
            item.save()
            messages.success(request, 'Quantidade atualizada!')
        else:
            messages.error(request, 'Quantidade maior que o estoque disponível!')
    
    return redirect('carrinho:ver')