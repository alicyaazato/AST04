

def test_conexao(db_connection):
    assert db_connection == "Conexão Global Estabelecida"

def test_tipo_conexao(db_connection):
    assert "Global" in db_connection