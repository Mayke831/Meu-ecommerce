from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('produtos.urls')),  # Conecta as URLs dos produtos
    path('carrinho/', include('carrinho.urls')),
    path('pedidos/', include('pedidos.urls')),
    path('contas/', include('contas.urls')),
]

# Para mostrar as imagens durante desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)