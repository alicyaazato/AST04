import pytest


# Exercício 1 - verificador de idade

def pode_dirigir(idade):
    return idade >= 18


def test_pode_dirigir_maior_de_idade():
    # Arrange
    idade = 20
    esperado = True

    # Act
    resultado = pode_dirigir(idade)

    # Assert
    assert resultado is esperado


def test_nao_pode_dirigir_menor_de_idade():
    # Arrange
    idade = 16
    esperado = False

    # Act
    resultado = pode_dirigir(idade)

    # Assert
    assert resultado is esperado


# Exercício 2 - calculadora de descontos

def calcular_desconto(valor, percentual):
    # o desconto nunca pode passar de 50%
    if percentual > 50:
        percentual = 50
    return valor - (valor * percentual / 100)


def test_calcular_desconto_comum():
    # Arrange
    valor = 100
    percentual = 10
    esperado = 90

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == esperado


def test_calcular_desconto_limite_de_seguranca():
    # Arrange
    valor = 100
    percentual = 70  # deve cair para 50%
    esperado = 50

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == esperado


def test_calcular_desconto_com_valor_decimal():
    # Arrange
    valor = 10.50
    percentual = 15
    esperado = 8.925

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert - aqui dá dízima, então uso o approx
    assert resultado == pytest.approx(esperado)


# Exercício 3 - cadastro de senhas

def cadastrar_senha(senha):
    if len(senha) < 8:
        raise ValueError("Senha muito curta")
    return senha


def test_cadastrar_senha_valida():
    # Arrange
    senha = "1234567890"  # 10 caracteres
    esperado = "1234567890"

    # Act
    resultado = cadastrar_senha(senha)

    # Assert
    assert resultado == esperado


def test_cadastrar_senha_curta_levanta_erro():
    # Arrange
    senha = "123"

    # Act / Assert
    with pytest.raises(ValueError):
        cadastrar_senha(senha)


def test_cadastrar_senha_curta_mensagem_do_erro():
    # Arrange
    senha = "123"
    mensagem_esperada = "Senha muito curta"

    # Act - guardo a exceção pra olhar a mensagem depois
    with pytest.raises(ValueError) as exc_info:
        cadastrar_senha(senha)

    # Assert
    assert str(exc_info.value) == mensagem_esperada


# Exercício 4 - carrinho de compras

class CarrinhoDeCompras:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):
        self.itens.append(item)

    def remover_item(self, item):
        if item not in self.itens:
            raise ValueError("Item não encontrado")
        self.itens.remove(item)

    def listar_itens(self):
        return self.itens


def test_adicionar_item_no_carrinho():
    # Arrange
    carrinho = CarrinhoDeCompras()
    item = "Café"

    # Act
    carrinho.adicionar_item(item)

    # Assert
    assert item in carrinho.listar_itens()


def test_remover_item_do_carrinho():
    # Arrange - já começo com o item dentro pra poder remover
    carrinho = CarrinhoDeCompras()
    item = "Café"
    carrinho.adicionar_item(item)

    # Act
    carrinho.remover_item(item)

    # Assert
    assert item not in carrinho.listar_itens()


def test_remover_item_inexistente_levanta_erro():
    # Arrange
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_item("Café")
    item_inexistente = "Chá"
    mensagem_esperada = "Item não encontrado"

    # Act
    with pytest.raises(ValueError) as exc_info:
        carrinho.remover_item(item_inexistente)

    # Assert
    assert str(exc_info.value) == mensagem_esperada
