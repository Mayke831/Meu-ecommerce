from django.contrib import admin
from .models import Pedido, ItemPedido, Pagamento

class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ['produto', 'nome_produto', 'preco', 'quantidade', 'get_custo']

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'status', 'pagamento_confirmado', 'total', 'criado_em']
    list_filter = ['status', 'pagamento_confirmado', 'criado_em']
    search_fields = ['usuario__username', 'nome_completo', 'email']
    readonly_fields = ['criado_em', 'atualizado_em', 'subtotal', 'total']
    inlines = [ItemPedidoInline]

@admin.register(ItemPedido)
class ItemPedidoAdmin(admin.ModelAdmin):
    list_display = ['pedido', 'nome_produto', 'preco', 'quantidade', 'get_custo']

@admin.register(Pagamento)
class PagamentoAdmin(admin.ModelAdmin):
    list_display = ['pedido', 'metodo', 'status', 'valor', 'codigo_transacao', 'criado_em']
    list_filter = ['metodo', 'status', 'criado_em']
    search_fields = ['codigo_transacao', 'pedido__id']
    readonly_fields = ['codigo_transacao', 'criado_em', 'processado_em']