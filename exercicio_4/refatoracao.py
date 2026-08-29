# Código legado para refatorar:
import os
import pytest

@pytest.fixture
def gerenciamento():
    os.environ["APP_ENV"] = "testing"

    yield

    del os.environ["APP_ENV"]


def test_processamento_de_dados():
   # Setup manual
   banco_falso = ["item1", "item2"]

   # Execução
   banco_falso.append("item3")

   # Asserções
   assert len(banco_falso) == 3

def test_limpeza_appenv():
    assert "APP_ENV" not in os.environ

    