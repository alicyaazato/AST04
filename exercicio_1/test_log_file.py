import os
import pytest


@pytest.fixture
def arquivo_log():
    caminho = "test_log.txt"          # Setup: define o caminho

    yield caminho                            # Entrega o caminho pro teste usar
    
    # Teardown: só remove se realmente existir
    if os.path.exists(caminho):
        os.remove(caminho)


def test_escrita_log(arquivo_log):
    dados = "Teste de log"

    with open(arquivo_log, "w") as f:
        f.write(dados)

    assert os.path.exists(arquivo_log)
