from django.contrib import admin
from .models import Categoria, Produto

# Como mostrar as categorias no admin
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'criado_em']
    prepopulated_fields = {'slug': ('nome',)}

# Como mostrar os produtos no admin  
@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'categoria', 'preco', 'estoque', 'disponivel', 'criado_em']
    list_filter = ['categoria', 'disponivel', 'criado_em']
    list_editable = ['preco', 'estoque', 'disponivel']
    search_fields = ['nome', 'descricao']
    prepopulated_fields = {'slug': ('nome',)}