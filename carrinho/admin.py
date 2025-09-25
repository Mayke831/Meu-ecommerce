from django.contrib import admin
from .models import Carrinho, ItemCarrinho

# Mostra os itens dentro do carrinho no admin
class ItemCarrinhoInline(admin.TabularInline):
    model = ItemCarrinho
    extra = 0

# Como mostrar o carrinho no admin
@admin.register(Carrinho)
class CarrinhoAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'get_total_itens', 'get_total_preco', 'criado_em']
    list_filter = ['criado_em']
    inlines = [ItemCarrinhoInline]

@admin.register(ItemCarrinho)
class ItemCarrinhoAdmin(admin.ModelAdmin):
    list_display = ['carrinho', 'produto', 'quantidade', 'get_custo']