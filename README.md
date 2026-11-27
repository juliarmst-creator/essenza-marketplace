
# Essenza | Marketplace

> O essencial é extraordinário.

Marketplace desenvolvido como projeto acadêmico da disciplina de Construção de Backend, utilizando Django, Django REST Framework e tecnologias web.

## 1. Identificação acadêmica

- **Aluna:** Júlia Ramos dos Santos
- **Instituição:** IESB
- **Curso:** Análise e Desenvolvimento de Sistemas
- **Disciplina:** Construção de Backend
- **Atividade:** Projeto 5 — Marketplace
- **Semestre:** 2026.2
- **Data:** 27/11/2026

---

## 2. Sobre o projeto

A Essenza é um marketplace de produtos relacionados a design, decoração, moda, tecnologia, acessórios e livros.

O projeto foi desenvolvido com o objetivo de aplicar os conhecimentos adquiridos durante a disciplina, integrando modelagem de dados, autenticação, controle de permissões, sessões, transações atômicas, APIs REST e desenvolvimento de interfaces web.

Além dos requisitos funcionais, desenvolvi uma identidade visual própria para a plataforma, buscando proporcionar uma experiência de navegação agradável, organizada e intuitiva.

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.14.10 | Linguagem de programação |
| Django 6.1.3 | Framework Backend |
| Django REST Framework 3.18.3 | Desenvolvimento da API REST |
| SQLite | Banco de dados local |
| Django ORM | Manipulação e consulta de dados |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade |
| Fetch API | Comunicação com o Backend |
| localStorage | Persistência de informações no navegador |
| Git e GitHub | Controle de versão |
| VS Code | Ambiente de desenvolvimento |

## 4. Funcionalidades implementadas

### Marketplace

- Catálogo dinâmico de produtos.
- Pesquisa por nome.
- Filtro por categoria.
- Filtro por preço.
- Ordenação dos produtos.
- Carrinho de compras utilizando sessões.
- Alteração da quantidade de produtos.
- Remoção de produtos do carrinho.
- Autenticação de usuários.
- Finalização de pedidos.
- Controle de estoque.
- Registro do preço histórico de cada item.
- Interface personalizada e responsiva.

### Administração e vendedores

- Cadastro de categorias e produtos.
- Gerenciamento de pedidos.
- Associação automática do produto ao vendedor.
- Isolamento dos produtos de cada vendedor.
- Controle de permissões administrativas.
- Painel personalizado do vendedor.
- Relatório de desempenho por produto.
- Consulta de preços e estoque.

### Avaliações

- Avaliações com notas de 1 a 5 estrelas.
- Comentários de até 500 caracteres.
- Identificação de compra verificada.
- Restrição a compradores com pedidos pagos ou enviados.
- Bloqueio de avaliações duplicadas.
- Validação das notas no Backend e no banco de dados.

## 5. Arquitetura do sistema

O projeto utiliza a arquitetura MVT (Model, View e Template) do Django, complementada pelo Django REST Framework.

- **Model:** representa os dados e seus relacionamentos.
- **View:** processa as requisições e regras de negócio.
- **Template:** apresenta as informações ao usuário.
- **Serializer:** converte e valida os dados utilizados pela API REST.
- **URL:** direciona as requisições para suas respectivas Views.

Fluxo simplificado:

```text
Usuario
   |
Interface HTML, CSS e JavaScript
   |
Views / API REST
   |
Regras de negocio e Serializers
   |
Django ORM
   |
Banco de dados SQLite
```

## 6. Modelagem do banco de dados

Foram desenvolvidos cinco Models principais.

### Categoria

Responsável pela organização dos produtos.

- Nome único da categoria.

### Produto

Representa os produtos comercializados no marketplace.

- Vendedor.
- Categoria.
- Nome.
- Descrição.
- Preço.
- Estoque.

### Pedido

Representa uma compra realizada pelo cliente.

- Comprador.
- Status.
- Data de criação.
- Valor total calculado a partir dos itens.

Os status utilizados são:

- ABERTO
- PAGO
- ENVIADO
- CANCELADO

### ItemPedido

Representa os produtos associados a um pedido.

- Pedido.
- Produto.
- Quantidade.
- Preço unitário histórico.
- Subtotal calculado.

### Avaliacao

Representa a opinião de um comprador sobre determinado produto.

- Produto.
- Comprador.
- Nota.
- Comentário.
- Data de criação.

Foi implementada uma restrição de unicidade para impedir que um mesmo comprador avalie o mesmo produto mais de uma vez.

### Relacionamentos

```mermaid
erDiagram
    USER ||--o{ PRODUTO : vende
    USER ||--o{ PEDIDO : realiza
    CATEGORIA ||--o{ PRODUTO : classifica
    PEDIDO ||--o{ ITEMPEDIDO : possui
    PRODUTO ||--o{ ITEMPEDIDO : integra
    USER ||--o{ AVALIACAO : publica
    PRODUTO ||--o{ AVALIACAO : recebe
```

A autorização para publicar uma avaliação é verificada por meio dos itens dos pedidos pagos ou enviados do comprador.

## 7. Instalação e execução

### Pré-requisitos

- Python.
- Git.
- Terminal ou VS Code.

### Clonar o repositório

Clone este repositório pelo GitHub e abra a pasta do projeto no VS Code.

### Criar o ambiente virtual

```powershell
python -m venv venv
```

### Ativar o ambiente virtual no Windows

```powershell
.\venv\Scripts\Activate.ps1
```

Caso o PowerShell bloqueie a execução do script, utilize:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Depois, execute novamente a ativação.

Essa configuração é temporária e limitada ao processo atual do terminal.

### Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### Aplicar as migrations

```powershell
python manage.py migrate
```

### Criar um administrador

```powershell
python manage.py createsuperuser
```

### Popular o marketplace

Foi desenvolvido um comando personalizado para cadastrar os dados demonstrativos do marketplace.

```powershell
python manage.py popular_loja
```

Siga as instruções apresentadas pelo comando, quando solicitado.

### Verificar o projeto

```powershell
python manage.py check
```

### Iniciar o servidor

```powershell
python manage.py runserver
```

Acesse:

- Marketplace: http://127.0.0.1:8000/
- Administração: http://127.0.0.1:8000/admin/
- API de produtos: http://127.0.0.1:8000/api/produtos/
- Painel do vendedor: http://127.0.0.1:8000/vendedor/

## 8. Endpoints e rotas

| Método | Rota | Finalidade |
|---|---|---|
| GET | `/` | Catálogo |
| GET | `/carrinho/` | Visualizar carrinho |
| POST | `/carrinho/adicionar/<id>/` | Adicionar produto |
| POST | `/carrinho/remover/<id>/` | Remover produto |
| POST | `/carrinho/atualizar/<id>/` | Atualizar quantidade |
| POST | `/checkout/` | Finalizar compra |
| GET | `/api/produtos/` | Listar produtos |
| POST | `/api/produtos/` | Cadastrar produto |
| POST | `/api/pedidos/` | Criar pedido |
| GET | `/vendedor/` | Painel do vendedor |
| GET | `/avaliar/<id>/` | Consultar avaliações |
| POST | `/avaliar/<id>/` | Publicar avaliação |

A leitura da API de produtos é pública. As operações de escrita da API exigem autenticação.

A criação de pedidos utiliza dados aninhados, permitindo enviar vários itens em uma única requisição.

### Exemplo de requisição

```json
{
  "itens": [
    {
      "produto": 1,
      "quantidade": 1
    }
  ]
}
```

### Exemplo real de resposta obtida durante os testes

Status HTTP: 201 Created

```json
{
  "id": 2,
  "status": "ABERTO",
  "criado_em": "2026-11-27T15:09:49.638175-03:00",
  "itens": [
    {
      "produto": 1,
      "quantidade": 1,
      "preco_unitario": "89.90"
    }
  ]
}
```

O preço unitário é determinado pelo servidor, evitando que o cliente manipule o valor enviado na requisição.

## 9. Carrinho e sessões

O carrinho utiliza sessões do Django para armazenar os produtos e suas respectivas quantidades.

O usuário pode adicionar produtos antes de realizar o login.

Após a autenticação, o conteúdo do carrinho permanece disponível para a finalização da compra.

O JavaScript utiliza Fetch API para realizar operações e atualizar informações da interface sem depender exclusivamente do recarregamento da página.

Também foi utilizado localStorage para informações do carrinho na interface.

A sessão do Django permanece responsável pelos dados utilizados no checkout.

## 10. Atomicidade e controle de estoque

A finalização da compra utiliza `transaction.atomic()` para garantir que as operações relacionadas ao pedido sejam realizadas como uma única transação.

Durante o checkout:

1. Os produtos e as quantidades são identificados.
2. A disponibilidade de estoque é verificada.
3. O pedido é criado.
4. Os itens são registrados.
5. O estoque é atualizado.
6. O carrinho é limpo após o sucesso da operação.

Caso ocorra uma falha durante a transação, as alterações são desfeitas por meio de rollback.

### Demonstração pelo Django Shell

Foi simulada uma falha proposital após a criação de um pedido, do registro de um item e da diminuição do estoque.

Resultado obtido:

```text
Falha simulada: Falha proposital durante a compra
Estoque antes: 19
Estoque depois: 19
Pedidos antes: 2
Pedidos depois: 2
Itens antes: 3
Itens depois: 3
SUCESSO: atomicidade comprovada!
```

| Informação | Antes | Depois |
|---|---:|---:|
| Estoque | 19 | 19 |
| Pedidos | 2 | 2 |
| Itens | 3 | 3 |

Os resultados demonstram que nenhuma alteração parcial permaneceu registrada após a falha simulada.

O projeto também utiliza validação de estoque e operações com expressões F do Django.

## 11. Preservação do preço histórico

O preço unitário é armazenado no Model ItemPedido no momento da compra.

Durante os testes, uma Camiseta Essential foi adquirida por R$ 79,90. Posteriormente, seu preço de catálogo foi alterado para R$ 99,90.

O pedido anterior continuou apresentando o preço original de R$ 79,90.

Isso demonstra que alterações futuras no preço do produto não modificam automaticamente o histórico das compras.

## 12. Segurança e permissões

Foram implementados mecanismos de controle de acesso:

- Autenticação de usuários.
- Proteção CSRF nos formulários.
- Restrição de operações administrativas.
- Isolamento dos produtos dos vendedores.
- Associação automática do vendedor ao produto.
- Validação das informações recebidas pela API.
- Restrição de acesso ao painel do vendedor.
- Verificação de elegibilidade para avaliações.
- Bloqueio de avaliações duplicadas.

Durante os testes, foram utilizadas duas contas diferentes de vendedores.

Cada vendedor visualizou apenas seus próprios produtos na administração e não pôde escolher outro vendedor no formulário de cadastro.

Também foi confirmado que uma conta comum de cliente não possui acesso ao painel administrativo.

Senhas e o banco de dados local não devem ser publicados no repositório.

## 13. Desafios extras

### 13.1. Filtros na API REST

Implementado e testado.

Foram adicionados filtros por categoria e faixa de preço.

Exemplos:

```text
/api/produtos/?categoria=Tecnologia

/api/produtos/?preco_max=100

/api/produtos/?preco_min=50&preco_max=150

/api/produtos/?categoria=Tecnologia&preco_max=200
```

Os filtros podem ser utilizados individualmente ou combinados.

### 13.2. Relatório de vendas utilizando ORM

Implementado e testado.

Foi desenvolvido um painel personalizado para os vendedores, utilizando recursos do Django ORM:

- Sum.
- F.
- ExpressionWrapper.
- DecimalField.
- aggregate.
- annotate.

O painel apresenta a quantidade de produtos cadastrados, unidades em pedidos, valor total em pedidos, desempenho por produto e estoque.

O relatório considera pedidos não cancelados, inclusive pedidos em aberto. Portanto, seus valores não representam necessariamente pagamentos recebidos.

Resultado observado com o vendedor vend2:

| Indicador | Resultado |
|---|---:|
| Produtos cadastrados | 5 |
| Unidades em pedidos | 3 |
| Valor total em pedidos | R$ 159,70 |

### 13.3. Sistema de avaliações

Implementado e testado.

O sistema verifica se o usuário possui um pedido pago ou enviado contendo o produto antes de permitir a avaliação.

Para validar essa funcionalidade, foi simulado um pedido concluído no ambiente acadêmico, sem pagamento real.

Foram realizados testes de:

- Publicação de avaliação autorizada.
- Bloqueio de avaliações duplicadas.
- Bloqueio de avaliações sem compra.
- Validação de notas.
- Exigência de autenticação.

### 13.4. Gateway de pagamento

Não implementado nesta versão.

A integração com Stripe ou Mercado Pago em ambiente sandbox permanece como possibilidade de evolução do projeto.

Nenhum pagamento real é processado.

### 13.5. PostgreSQL e deploy

Não implementado nesta versão.

O projeto funciona localmente utilizando SQLite e o servidor de desenvolvimento do Django.

A migração para PostgreSQL e a publicação em ambiente de produção são melhorias futuras.

## 14. Testes automatizados

Foram desenvolvidos 29 testes automatizados para verificar as funcionalidades e regras de negócio.

Para executá-los:

```powershell
python manage.py test --verbosity 2
```

### Resultado obtido

| Grupo | Testes aprovados |
|---|---:|
| API REST | 7 |
| Administração e vendedores | 3 |
| Carrinho | 3 |
| Checkout e atomicidade | 4 |
| Autenticação | 2 |
| Desafios extras | 10 |
| Total | 29 |

```text
Ran 29 tests in 64.749s

OK
```

- Testes aprovados: 29.
- Falhas: 0.
- Erros: 0.

Os testes utilizam um banco de dados separado, preservando os registros do ambiente local.

## 15. Etapas do desenvolvimento

O desenvolvimento foi realizado de forma incremental, seguindo as seguintes etapas:

1. Preparação do ambiente de desenvolvimento.
2. Criação do ambiente virtual.
3. Instalação do Django e Django REST Framework.
4. Criação do projeto e da aplicação loja.
5. Configuração das preferências do projeto.
6. Modelagem do banco de dados.
7. Criação e aplicação das migrations.
8. Configuração da administração.
9. Implementação do isolamento dos vendedores.
10. Cadastro dos dados demonstrativos.
11. Desenvolvimento do carrinho por sessões.
12. Implementação do checkout transacional.
13. Criação dos Serializers.
14. Desenvolvimento dos endpoints REST.
15. Desenvolvimento da interface Essenza.
16. Integração do catálogo com Fetch API.
17. Testes manuais das funcionalidades.
18. Implementação dos filtros da API.
19. Desenvolvimento do painel do vendedor.
20. Implementação das avaliações.
21. Execução dos testes automatizados.
22. Demonstração de atomicidade pelo Shell.
23. Preparação da documentação e do versionamento.

## 16. Dificuldades encontradas e soluções

### Bloqueio do ambiente virtual pelo PowerShell

Durante a configuração inicial, o PowerShell bloqueou a execução do script de ativação do ambiente virtual.

A dificuldade foi resolvida utilizando uma configuração temporária de execução de scripts, limitada ao processo atual do terminal.

### Controle de acesso dos vendedores

Foi necessário garantir que um vendedor não pudesse visualizar ou cadastrar produtos em nome de outro vendedor.

A solução utilizou filtros no QuerySet administrativo, ocultação do campo vendedor e associação automática ao usuário autenticado.

### Falhas durante o checkout

Um dos principais desafios foi garantir que uma compra com estoque insuficiente ou uma falha intermediária não deixasse registros incompletos.

Utilizei transações atômicas e testes com falhas simuladas para validar o rollback.

### Comportamento dos endpoints

Durante os testes da API, foram observadas respostas HTTP 403 e 405.

Compreendi que esses retornos faziam parte do comportamento esperado da API quando uma requisição não possuía autorização ou utilizava um método HTTP não permitido.

### Erro de importação no painel do vendedor

Durante a implementação do relatório ORM, ocorreu o erro:

```text
NameError: name 'ExpressionWrapper' is not defined
```

A solução foi realizar corretamente a importação das classes utilizadas nos cálculos do painel.

### Formatação dos valores monetários

O valor total dos pedidos apareceu inicialmente com muitas casas decimais, comprometendo o layout.

Utilizei o filtro `floatformat:2` nos Templates para apresentar os valores com duas casas decimais.

### Erro na criação do Model Avaliacao

Durante a criação das migrations, ocorreu:

```text
NameError: name 'MinValueValidator' is not defined
```

O problema foi resolvido importando MinValueValidator e MaxValueValidator antes da definição do Model.

### Erro de indentação

Durante a implementação da View de avaliações, ocorreu:

```text
IndentationError: unexpected unindent
```

A causa foi o desalinhamento do decorador `@login_required`.

Após corrigir a indentação, a verificação do Django foi executada novamente com sucesso.

### Controle de avaliações

Foi necessário garantir que somente compradores autorizados pudessem avaliar um produto.

A solução consistiu em verificar os itens dos pedidos pagos ou enviados e implementar validações no Backend e restrições no banco de dados.

## 17. Identidade visual

Além da implementação do Backend, desenvolvi uma identidade visual própria para o marketplace.

O nome Essenza foi utilizado para representar uma proposta de produtos essenciais, modernos e selecionados.

### Paleta de cores

| Cor | Código |
|---|---|
| Verde escuro | #173D32 |
| Verde suave | #718B75 |
| Creme | #F7F5EF |
| Branco | #FFFFFF |
| Texto | #222222 |

A interface utiliza uma estética minimalista, com destaque para a organização dos produtos, navegação simples e consistência visual.

As imagens dos produtos são ilustrativas e carregadas de fontes externas.

## 18. Capturas de tela

As evidências visuais do funcionamento do projeto serão organizadas na pasta `docs/prints`.

### Página inicial

![Página inicial da Essenza](docs/prints/01-inicio.png)

### Catálogo de produtos

![Catálogo](docs/prints/02-catalogo.png)

### Carrinho de compras

![Carrinho](docs/prints/03-carrinho.png)

### Checkout

![Checkout](docs/prints/04-checkout.png)

### Administração e isolamento dos vendedores

![Administração](docs/prints/05-admin.png)

### API REST

![API REST](docs/prints/06-api.png)

### Filtros da API

![Filtros](docs/prints/07-filtros-api.png)

### Painel do vendedor

![Painel do vendedor](docs/prints/08-painel-vendedor.png)

### Desempenho por produto

![Relatório](docs/prints/09-relatorio.png)

### Avaliação publicada

![Avaliação](docs/prints/10-avaliacao.png)

### Bloqueio de avaliação não autorizada

![Restrição de avaliação](docs/prints/11-bloqueio-avaliacao.png)

### Testes automatizados

![29 testes aprovados](docs/prints/12-testes.png)

### Demonstração de atomicidade

![Atomicidade](docs/prints/13-atomicidade.png)

## 19. Estrutura do projeto

```text
marketplace/
├── docs/
│   └── prints/
├── loja/
│   ├── management/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── api_views.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── marketplace/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## 20. Conclusão

O desenvolvimento da Essenza possibilitou aplicar, na prática, diversos conhecimentos adquiridos durante a disciplina de Construção de Backend.

O projeto contribuiu para meu aprendizado sobre modelagem de dados, autenticação, permissões, APIs REST, sessões, transações atômicas e testes automatizados.

Durante o desenvolvimento, enfrentei dificuldades relacionadas à configuração do ambiente, importações, indentação, controle de acesso e apresentação das informações. A resolução desses problemas foi importante para compreender melhor o funcionamento do Django e a integração entre Backend e Frontend.

Além dos requisitos principais, implementei três desafios extras: filtros na API REST, relatório de vendedores utilizando ORM e avaliações de produtos com validação de compra.

Ao final da execução dos testes, obtive 29 testes aprovados, sem falhas ou erros, além da comprovação de atomicidade por meio do Django Shell.

Como melhorias futuras, pretendo implementar um gateway de pagamento em ambiente sandbox, utilizar PostgreSQL e disponibilizar a aplicação em um ambiente de produção.

---

Desenvolvido por Júlia Ramos dos Santos para a disciplina de Construção de Backend — IESB, 2026.
