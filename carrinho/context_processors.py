from .models import Carrinho

def carrinho_context(request):
    """Adiciona informações do carrinho em todas as páginas"""
    
    carrinho = None
    total_itens = 0
    
    try:
        if request.user.is_authenticated:
            # Se estiver logado
            carrinho = Carrinho.objects.get(usuario=request.user)
        else:
            # Se não estiver logado
            if request.session.session_key:
                carrinho = Carrinho.objects.get(session_key=request.session.session_key)
        
        if carrinho:
            total_itens = carrinho.get_total_itens()
    
    except Carrinho.DoesNotExist:
        # Se não tiver carrinho, deixa zero
        pass
    
    return {
        'carrinho_global': carrinho,
        'total_itens_carrinho': total_itens,
    }