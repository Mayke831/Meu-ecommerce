from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from carrinho.models import Carrinho, ItemCarrinho
from .models import Pedido, ItemPedido, Pagamento
from .forms import PedidoForm
from .payment_forms import PagamentoForm, PagamentoPIXForm, PagamentoCartaoForm, PagamentoBoletoForm
import random
import string
from datetime import date, timedelta

def get_carrinho(request):
    """Pega o carrinho do usuário"""
    if request.user.is_authenticated:
        try:
            return Carrinho.objects.get(usuario=request.user)
        except Carrinho.DoesNotExist:
            return None
    else:
        if request.session.session_key:
            try:
                return Carrinho.objects.get(session_key=request.session.session_key)
            except Carrinho.DoesNotExist:
                return None
    return None

def gerar_codigo_transacao():
    """Gera um código único para a transação"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))

def gerar_qr_code_pix(valor, nome):
    """Simula a geração de um código QR PIX"""
    return f"00020101021126580014BR.GOV.BCB.PIX013636d1f17a-9ab6-44e7-8204-9d4de96a7e5652040000530398654{valor:.2f}5802BR5913{nome[:13]}6009SAO PAULO62070503***6304"

@login_required
def checkout(request):
    """Página para finalizar a compra - DADOS DE ENTREGA"""
    carrinho = get_carrinho(request)
    
    if not carrinho or not carrinho.itens.exists():
        messages.error(request, 'Seu carrinho está vazio!')
        return redirect('carrinho:ver')
    
    if request.method == 'POST':
        form = PedidoForm(request.POST, user=request.user)
        
        if form.is_valid():
            # Cria o pedido (sem pagamento ainda)
            with transaction.atomic():
                pedido = form.save(commit=False)
                pedido.usuario = request.user
                pedido.subtotal = carrinho.get_total_preco()
                pedido.total = carrinho.get_total_preco()
                pedido.save()
                
                # Cria os itens do pedido
                for item_carrinho in carrinho.itens.all():
                    ItemPedido.objects.create(
                        pedido=pedido,
                        produto=item_carrinho.produto,
                        nome_produto=item_carrinho.produto.nome,
                        preco=item_carrinho.produto.preco,
                        quantidade=item_carrinho.quantidade
                    )
                
                # Redireciona para escolha do pagamento
                return redirect('pedidos:pagamento', pedido_id=pedido.id)
    
    else:
        form = PedidoForm(user=request.user)
    
    context = {
        'form': form,
        'carrinho': carrinho,
    }
    
    return render(request, 'pedidos/checkout.html', context)

@login_required
def escolher_pagamento(request, pedido_id):
    """Escolha do método de pagamento - CORRIGIDO O RETORNO"""
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    
    # ----------------------------------------------------------------
    # CORREÇÃO: Se o pagamento existe (e é uma requisição GET), 
    # significa que o usuário está voltando para escolher outro método.
    # O pagamento existente deve ser excluído para permitir uma nova escolha.
    
    # Verifica se existe um objeto Pagamento e se a requisição não é POST
    if request.method == 'GET' and hasattr(pedido, 'pagamento'):
        # Exclui o pagamento existente
        try:
            pedido.pagamento.delete()
            messages.info(request, "Escolha um novo método de pagamento.")
        except Pagamento.DoesNotExist:
             pass # Pagamento já foi excluído
    # ----------------------------------------------------------------
    
    if request.method == 'POST':
        form = PagamentoForm(request.POST)
        if form.is_valid():
            metodo = form.cleaned_data['metodo']
            
            # Cria o pagamento (agora que o antigo foi excluído)
            pagamento = Pagamento.objects.create(
                pedido=pedido,
                metodo=metodo,
                valor=pedido.total,
                codigo_transacao=gerar_codigo_transacao()
            )
            
            return redirect('pedidos:processar_pagamento', pedido_id=pedido.id)
    else:
        form = PagamentoForm()
    
    context = {
        'form': form,
        'pedido': pedido,
    }
    
    return render(request, 'pedidos/escolher_pagamento.html', context)

@login_required
def processar_pagamento(request, pedido_id):
    """Processa o pagamento conforme o método escolhido"""
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    pagamento = get_object_or_404(Pagamento, pedido=pedido)
    
    context = {
        'pedido': pedido,
        'pagamento': pagamento,
    }
    
    # PIX
    if pagamento.metodo == 'pix':
        if request.method == 'POST':
            form = PagamentoPIXForm(request.POST)
            if form.is_valid():
                return finalizar_pagamento(request, pedido, pagamento)
        else:
            form = PagamentoPIXForm()
            # Gera dados do PIX
            pagamento.chave_pix = "ecommerce@exemplo.com"
            pagamento.qr_code = gerar_qr_code_pix(float(pagamento.valor), "MINHA LOJA")
            pagamento.save()
        
        context['form'] = form
        return render(request, 'pedidos/pagamento_pix.html', context)
    
    # Cartão de Crédito/Débito
    elif pagamento.metodo in ['cartao_credito', 'cartao_debito']:
        if request.method == 'POST':
            form = PagamentoCartaoForm(request.POST)
            if form.is_valid():
                # Salva dados mascarados do cartão
                numero = form.cleaned_data['numero_cartao']
                pagamento.numero_cartao_mascarado = f"**** **** **** **** {numero[-4:]}"
                pagamento.nome_portador = form.cleaned_data['nome_portador']
                pagamento.save()
                
                return finalizar_pagamento(request, pedido, pagamento)
        else:
            form = PagamentoCartaoForm()
        
        context['form'] = form
        return render(request, 'pedidos/pagamento_cartao.html', context)
    
    # Boleto
    elif pagamento.metodo == 'boleto':
        if request.method == 'POST':
            form = PagamentoBoletoForm(request.POST)
            if form.is_valid():
                return finalizar_pagamento(request, pedido, pagamento, boleto=True)
        else:
            form = PagamentoBoletoForm()
            # Gera dados do boleto
            pagamento.data_vencimento = date.today() + timedelta(days=3)
            pagamento.codigo_barras = f"03399{random.randint(100000000000, 999999999999)}{int(pagamento.valor * 100):010d}"
            pagamento.linha_digitavel = f"03399.{pagamento.codigo_barras[5:10]} {pagamento.codigo_barras[10:15]}.{pagamento.codigo_barras[15:21]} {pagamento.codigo_barras[21:22]} {pagamento.codigo_barras[22:]}"
            pagamento.save()
        
        context['form'] = form
        return render(request, 'pedidos/pagamento_boleto.html', context)

def finalizar_pagamento(request, pedido, pagamento, boleto=False):
    """Finaliza o pagamento e atualiza o estoque"""
    with transaction.atomic():
        # Simula processamento do pagamento
        sucesso_pagamento = True  # Em produção, aqui seria a integração real
        
        if sucesso_pagamento:
            if boleto:
                pagamento.status = 'pendente'  # Boleto fica pendente até pagamento
                messages.success(request, 'Boleto gerado com sucesso! Efetue o pagamento até a data de vencimento.')
            else:
                pagamento.status = 'aprovado'
                pedido.status = 'confirmado'
                pedido.pagamento_confirmado = True
                
                # Atualiza estoque apenas quando pagamento é aprovado
                carrinho = get_carrinho(request)
                if carrinho:
                    for item_carrinho in carrinho.itens.all():
                        produto = item_carrinho.produto
                        produto.estoque -= item_carrinho.quantidade
                        produto.save()
                    
                    # Limpa o carrinho
                    carrinho.delete()
                
                messages.success(request, 'Pagamento aprovado com sucesso!')
        else:
            pagamento.status = 'recusado'
            messages.error(request, 'Pagamento recusado. Tente novamente.')
            return redirect('pedidos:processar_pagamento', pedido_id=pedido.id)
        
        pagamento.processado_em = timezone.now()
        pagamento.save()
        pedido.save()
        
        return redirect('pedidos:sucesso', pedido_id=pedido.id)

@login_required
def pedido_sucesso(request, pedido_id):
    """Página de confirmação do pedido"""
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    
    context = {
        'pedido': pedido,
    }
    
    return render(request, 'pedidos/sucesso.html', context)

@login_required
def meus_pedidos(request):
    """Lista os pedidos do usuário"""
    pedidos = Pedido.objects.filter(usuario=request.user)
    
    context = {
        'pedidos': pedidos,
    }
    
    return render(request, 'pedidos/meus_pedidos.html', context)

@login_required
def detalhe_pedido(request, pedido_id):
    """Mostra os detalhes de um pedido específico"""
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    
    context = {
        'pedido': pedido,
    }
    
    return render(request, 'pedidos/detalhe_pedido.html', context)