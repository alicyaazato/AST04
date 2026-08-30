class Cliente:
    def __init__(self, nome: str, email: str, cpf: str, saldo_cupom: float = 0.0):
        self.nome = nome
        self.email = email
        self.cpf = cpf
        self.__saldo_cupom = saldo_cupom

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, email={self._email!r}, cpf={self.__cpf!r})"

    def __str__(self):
        cpf_sem_formatacao = self.__cpf.replace('.', '').replace('-', '')
        return f"Cliente: {self.nome} | CPF: {cpf_sem_formatacao}"
    
    def cpf_valido(self, cpf: str):
        if len(cpf) != 14:
            return False
        apenas_digitos = cpf.replace('.', '').replace('-', '')
        if not apenas_digitos.isdigit():
            return False
        return True


    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, valor):
        if self.cpf_valido(valor):
            self.__cpf = valor
        else:
            raise ValueError("CPF inválido! Deve conter 11 dígitos e ser válido.")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if '@' not in valor:
            raise ValueError("Email inválido! Deve conter '@'.")

        antes, depois = valor.split('@', 1)
        if not antes or not depois:
            raise ValueError("Email inválido! Deve existir texto antes e depois do '@'.")

        self._email = valor

    def get_saldo_cupom(self):
        return self.__saldo_cupom

    def adicionar_cupom(self, valor: float):
        if valor <= 0:
            raise ValueError("Valor do cupom deve ser positivo.")
        self.__saldo_cupom += valor


if __name__ == "__main__":
    cliente = Cliente("Maria Silva", "maria@email.com", "123.456.789-01")
    print(str(cliente))
    print(repr(cliente))

    try:
        Cliente("Ana", "emailinvalido", "123.456.789-01")
    except ValueError as erro:
        print(f"Erro de email: {erro}")

    try:
        Cliente("Ana", "ana@email.com", "12345678901")
    except ValueError as erro:
        print(f"Erro de cpf: {erro}")
