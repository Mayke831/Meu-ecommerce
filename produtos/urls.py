from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    # Página inicial dos produtos
    path('', views.lista_produtos, name='lista'),
    
    # Página de um produto específico
    path('produto/<slug:slug>/', views.detalhe_produto, name='detalhe'),
    
    # Página de uma categoria
    path('categoria/<slug:slug>/', views.produtos_categoria, name='categoria'),
]