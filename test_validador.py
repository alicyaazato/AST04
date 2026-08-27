#from validador import validar_acesso

#def test_acesso_permitido():
 #   resultado = validar_acesso(20, True)
  #  assert resultado == "Acesso Permitido"
#def test_menor_de_idade():
 #   resultado = validar_acesso(15, False)
  #  assert resultado == "Acesso Negado: Menor de Idade"
    
   
import pytest

from validador import validar_acesso


def test_acesso_permitido():
    resultado = validar_acesso(20, True)
    assert resultado == "Acesso Permitido"


def test_menor_de_idade():
    resultado = validar_acesso(15, False)
    assert resultado == "Acesso Negado: Menor de Idade"


def test_maior_de_idade_nao_autorizado():
    resultado = validar_acesso(20, False)
    assert resultado == "Acesso Negado: Não Autorizado"


def test_idade_invalida():
    with pytest.raises(ValueError):
        validar_acesso(-1, True)

