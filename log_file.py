import pytest

@pytest.fixture
def usuario_padrao():
    return {"nome": "João", "idade": 30}

def test_nome_do_usuario(usuario_padrao):
    assert usuario_padrao["nome"] == "ana"
    