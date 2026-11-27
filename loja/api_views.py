from decimal import Decimal, InvalidOperation

from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import (
    IsAuthenticated,
    IsAuthenticatedOrReadOnly
)

from .models import Pedido, Produto
from .serializers import PedidoSerializer, ProdutoSerializer


class ProdutoListCreateView(generics.ListCreateAPIView):

    serializer_class = ProdutoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Produto.objects.select_related(
            'categoria'
        ).order_by('nome')

        categoria = self.request.query_params.get('categoria')

        if categoria:
            queryset = queryset.filter(
                categoria__nome__iexact=categoria
            )

        for parametro, filtro in [
            ('preco_min', 'preco__gte'),
            ('preco_max', 'preco__lte'),
        ]:
            valor = self.request.query_params.get(parametro)

            if valor is not None:
                try:
                    preco = Decimal(valor)

                    if not preco.is_finite() or preco < 0:
                        raise ValueError

                except (InvalidOperation, ValueError):
                    raise ValidationError({
                        parametro: 'Informe um preco valido.'
                    })

                queryset = queryset.filter(**{filtro: preco})

        return queryset

    def perform_create(self, serializer):
        serializer.save(vendedor=self.request.user)


class PedidoCreateView(generics.CreateAPIView):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]