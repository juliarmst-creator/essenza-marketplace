from django.urls import path

from . import api_views, views


urlpatterns = [
    path('vendedor/', views.painel_vendedor, name='painel_vendedor'),
    path('avaliar/<int:produto_id>/', views.avaliar_produto, name='avaliar_produto'),
    path(
        '',
        views.catalogo,
        name='catalogo'
    ),
    path(
        'carrinho/',
        views.ver_carrinho,
        name='carrinho'
    ),
    path(
        'carrinho/adicionar/<int:produto_id>/',
        views.adicionar_ao_carrinho,
        name='adicionar_carrinho'
    ),
    path(
        'carrinho/remover/<int:produto_id>/',
        views.remover_do_carrinho,
        name='remover_carrinho'
    ),
    path(
        'carrinho/atualizar/<int:produto_id>/',
        views.atualizar_carrinho,
        name='atualizar_carrinho'
    ),
    path(
        'checkout/',
        views.finalizar_compra,
        name='checkout'
    ),
    path(
        'api/produtos/',
        api_views.ProdutoListCreateView.as_view(),
        name='api-produtos'
    ),
    path(
        'api/pedidos/',
        api_views.PedidoCreateView.as_view(),
        name='api-pedidos'
    ),
]