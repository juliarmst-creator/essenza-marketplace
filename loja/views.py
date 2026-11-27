from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F, Sum, ExpressionWrapper, DecimalField
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from django.views.decorators.http import require_POST

from .models import ItemPedido, Pedido, Produto, Avaliacao
from django.db import IntegrityError


def catalogo(request):
    return render(request, 'loja/catalogo.html')


@require_POST
def adicionar_ao_carrinho(request, produto_id):
    get_object_or_404(Produto, pk=produto_id)

    carrinho = request.session.get('carrinho', {})
    chave = str(produto_id)

    carrinho[chave] = carrinho.get(chave, 0) + 1

    request.session['carrinho'] = carrinho
    request.session.modified = True

    if request.headers.get('x-requested-with') == 'fetch':
        return JsonResponse({
            'itens': sum(carrinho.values())
        })

    messages.success(request, 'Produto adicionado ao carrinho.')
    return redirect('carrinho')


@require_POST
def remover_do_carrinho(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    carrinho.pop(str(produto_id), None)

    request.session['carrinho'] = carrinho
    request.session.modified = True

    messages.success(request, 'Produto removido do carrinho.')
    return redirect('carrinho')


@require_POST
def atualizar_carrinho(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    chave = str(produto_id)

    try:
        quantidade = int(request.POST.get('quantidade', 1))
    except (ValueError, TypeError):
        messages.error(request, 'Quantidade invalida.')
        return redirect('carrinho')

    if chave in carrinho:
        if quantidade <= 0:
            carrinho.pop(chave, None)
        else:
            carrinho[chave] = quantidade

    request.session['carrinho'] = carrinho
    request.session.modified = True

    return redirect('carrinho')


def _montar_carrinho(request):
    carrinho = request.session.get('carrinho', {})

    produtos = Produto.objects.filter(
        pk__in=[int(k) for k in carrinho]
    )

    itens = []
    total = Decimal('0')

    for produto in produtos:
        qtd = carrinho[str(produto.pk)]
        subtotal = produto.preco * qtd
        total += subtotal

        itens.append({
            'produto': produto,
            'quantidade': qtd,
            'subtotal': subtotal
        })

    return itens, total


def ver_carrinho(request):
    itens, total = _montar_carrinho(request)

    return render(request, 'loja/carrinho.html', {
        'itens': itens,
        'total': total
    })


@login_required
@require_POST
def finalizar_compra(request):
    carrinho = request.session.get('carrinho', {})

    if not carrinho:
        messages.warning(request, 'Seu carrinho esta vazio.')
        return redirect('carrinho')

    try:
        with transaction.atomic():
            produtos = Produto.objects.select_for_update().filter(
                pk__in=[int(k) for k in carrinho]
            )

            por_id = {p.pk: p for p in produtos}

            # Valida o estoque de todos os produtos.
            for chave, qtd in carrinho.items():
                produto = por_id.get(int(chave))

                if produto is None or produto.estoque < qtd:
                    nome = produto.nome if produto else f'#{chave}'
                    raise ValueError(
                        f'Estoque insuficiente para "{nome}".'
                    )

            # Cria o pedido.
            pedido = Pedido.objects.create(
                comprador=request.user
            )

            # Registra os itens e atualiza o estoque.
            for chave, qtd in carrinho.items():
                produto = por_id[int(chave)]

                ItemPedido.objects.create(
                    pedido=pedido,
                    produto=produto,
                    quantidade=qtd,
                    preco_unitario=produto.preco
                )

                Produto.objects.filter(
                    pk=produto.pk
                ).update(estoque=F('estoque') - qtd)

    except ValueError as erro:
        messages.error(
            request,
            f'{erro} Nenhum item foi comprado.'
        )
        return redirect('carrinho')

    request.session['carrinho'] = {}

    messages.success(
        request,
        f'Pedido #{pedido.pk} realizado com sucesso!'
    )

    return redirect('catalogo')

    from django.db.models import Sum, ExpressionWrapper, DecimalField
from django.core.exceptions import PermissionDenied


@login_required
def painel_vendedor(request):
    if not request.user.is_staff:
        raise PermissionDenied

    produtos = Produto.objects.filter(
        vendedor=request.user
    )

    itens = ItemPedido.objects.filter(
        produto__vendedor=request.user
    ).exclude(pedido__status='CANCELADO')

    valor_item = ExpressionWrapper(
        F('quantidade') * F('preco_unitario'),
        output_field=DecimalField(
            max_digits=14, decimal_places=2
        )
    )

    resumo = itens.aggregate(
        unidades=Sum('quantidade'),
        total=Sum(valor_item)
    )

    relatorio = itens.values(
        'produto__nome'
    ).annotate(
        unidades=Sum('quantidade'),
        total=Sum(valor_item)
    ).order_by('-unidades')

    return render(request, 'loja/painel.html', {
        'produtos': produtos,
        'total_produtos': produtos.count(),
        'unidades': resumo['unidades'] or 0,
        'total_vendas': resumo['total'] or Decimal('0.00'),
        'relatorio': relatorio,
    })

@login_required
def avaliar_produto(request, produto_id):
    produto = get_object_or_404(Produto, pk=produto_id)

    pode_avaliar = ItemPedido.objects.filter(
        produto=produto,
        pedido__comprador=request.user,
        pedido__status__in=['PAGO', 'ENVIADO']
    ).exists()

    ja_avaliou = Avaliacao.objects.filter(
        produto=produto,
        comprador=request.user
    ).exists()

    if request.method == 'POST':

        if not pode_avaliar or ja_avaliou:
            raise PermissionDenied

        try:
            nota = int(request.POST.get('nota', '0'))
        except (ValueError, TypeError):
            nota = 0

        comentario = request.POST.get('comentario', '').strip()

        if not 1 <= nota <= 5:
            messages.error(request, 'Selecione uma nota de 1 a 5.')

        elif not comentario or len(comentario) > 500:
            messages.error(
                request,
                'Escreva um comentario de ate 500 caracteres.'
            )

        else:
            try:
                with transaction.atomic():
                    Avaliacao.objects.create(
                        produto=produto,
                        comprador=request.user,
                        nota=nota,
                        comentario=comentario
                    )

                messages.success(
                    request,
                    'Avaliacao publicada com sucesso!'
                )

            except IntegrityError:
                messages.error(request, 'Produto ja avaliado.')

        return redirect('avaliar_produto', produto_id=produto.id)

    return render(request, 'loja/avaliacoes.html', {
        'produto': produto,
        'avaliacoes': produto.avaliacoes.order_by('-criado_em'),
        'pode_avaliar': pode_avaliar,
        'ja_avaliou': ja_avaliou,
    })