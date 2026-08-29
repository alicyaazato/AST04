class Produto:
    def __init__(self, nome: str, categoria: str, preco: float):
        self.nome = nome
        self._categoria = categoria
        self.__preco = preco

    def __repr__(self):
        formato = f'Produto(nome={self.nome},' + \
                  f'categoria={self._categoria}, ' + \
                  f'preco={self.__preco})' 
        return formato

    def __str__(self):
        return f'{self.nome} ({self._categoria}) - R$ {self.__preco:.2f}'

    def get_preco(self):
        return self.__preco

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor: float):
        if valor > 0.0:
            self.__preco = valor
        else:
            raise  ValueError ("Preço Inválido")

        
