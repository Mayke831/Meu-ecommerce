from django.urls import path
from . import views

app_name = 'carrinho'

urlpatterns = [
    # Ver o carrinho
    path('', views.ver_carrinho, name='ver'),
    
    # Adicionar produto ao carrinho
    path('adicionar/<int:produto_id>/', views.adicionar_ao_carrinho, name='adicionar'),
    
    # Remover item do carrinho
    path('remover/<int:item_id>/', views.remover_do_carrinho, name='remover'),
    
    # Atualizar quantidade
    path('atualizar/<int:item_id>/', views.atualizar_quantidade, name='atualizar'),
]