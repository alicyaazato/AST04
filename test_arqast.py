import pytest

def pode_dirigir(idade):
    return idade >= 18 # idade(20) >= 18 (True) | idade(17) >= 18 (False)

# def test_pode_dirigir_maior_de_idade():
#     idade = 20
    
#     resultado = pode_dirigir(idade)

#     assert resultado

def test_nao_pode_dirigir_menor_de_idade():
    idade = 10

    assert pode_dirigir(idade)

