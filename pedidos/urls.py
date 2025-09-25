from django.urls import path
from . import views

app_name = 'pedidos'

urlpatterns = [
    # Finalizar compra - dados de entrega
    path('checkout/', views.checkout, name='checkout'),
    
    # Escolher método de pagamento
    path('pagamento/<int:pedido_id>/', views.escolher_pagamento, name='pagamento'),
    
    # Processar pagamento
    path('processar-pagamento/<int:pedido_id>/', views.processar_pagamento, name='processar_pagamento'),
    
    # Pedido criado com sucesso
    path('sucesso/<int:pedido_id>/', views.pedido_sucesso, name='sucesso'),
    
    # Meus pedidos
    path('meus-pedidos/', views.meus_pedidos, name='meus_pedidos'),
    
    # Detalhe de um pedido
    path('pedido/<int:pedido_id>/', views.detalhe_pedido, name='detalhe'),
]