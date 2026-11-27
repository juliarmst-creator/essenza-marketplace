from decimal import Decimal
from getpass import getpass

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission

from loja.models import Categoria, Produto


class Command(BaseCommand):
    help = 'Cadastra usuarios e produtos de demonstracao'

    def handle(self, *args, **options):
        User = get_user_model()

        usuarios = {}

        for nome in ['vend1', 'vend2', 'cliente']:
            usuario, criado = User.objects.get_or_create(
                username=nome
            )

            if criado:
                senha = getpass(f'Crie uma senha para {nome}: ')
                usuario.set_password(senha)

            usuario.is_staff = nome != 'cliente'
            usuario.save()

            usuarios[nome] = usuario

        permissoes = Permission.objects.filter(
            content_type__app_label='loja',
            codename__in=[
                'add_produto',
                'change_produto',
                'delete_produto',
                'view_produto',
            ]
        )

        for nome in ['vend1', 'vend2']:
            usuarios[nome].user_permissions.add(
                *permissoes
            )

        categorias = {}

        for nome in [
            'Decoracao',
            'Moda',
            'Tecnologia',
            'Acessorios',
            'Livros',
        ]:
            categoria, _ = Categoria.objects.get_or_create(
                nome=nome
            )
            categorias[nome] = categoria

        produtos = [
            ('Vaso de ceramica', 'Decoracao',
             'Ceramica com acabamento minimalista.',
             '89.90', 15, 'vend1'),

            ('Luminaria de mesa', 'Decoracao',
             'Iluminacao moderna e aconchegante.',
             '159.90', 8, 'vend1'),

            ('Camiseta Essential', 'Moda',
             'Camiseta basica de algodao.',
             '79.90', 20, 'vend2'),

            ('Bolsa Canvas', 'Moda',
             'Bolsa casual com design atemporal.',
             '119.90', 12, 'vend2'),

            ('Fone Bluetooth', 'Tecnologia',
             'Fone sem fio com design moderno.',
             '249.90', 10, 'vend1'),

            ('Teclado sem fio', 'Tecnologia',
             'Teclado compacto e minimalista.',
             '189.90', 7, 'vend2'),

            ('Garrafa termica', 'Acessorios',
             'Garrafa reutilizavel de 500 ml.',
             '99.90', 18, 'vend1'),

            ('Relogio Classic', 'Acessorios',
             'Relogio com acabamento elegante.',
             '199.90', 5, 'vend2'),

            ('Livro de Design', 'Livros',
             'Introducao ao design contemporaneo.',
             '69.90', 2, 'vend1'),

            ('Caderno Premium', 'Livros',
             'Caderno para anotacoes e projetos.',
             '39.90', 2, 'vend2'),
        ]

        for nome, cat, desc, preco, estoque, vend in produtos:
            Produto.objects.get_or_create(
                nome=nome,
                vendedor=usuarios[vend],
                defaults={
                    'categoria': categorias[cat],
                    'descricao': desc,
                    'preco': Decimal(preco),
                    'estoque': estoque,
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                'Dados de demonstracao cadastrados com sucesso!'
            )
        )