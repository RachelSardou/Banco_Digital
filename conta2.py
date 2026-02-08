class Conta:
    def __init__(self, nome, agencia, conta, saldo=0.0):
        self.nome = nome
        self.agencia = agencia
        self.conta = conta
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return True
        return False

    def sacar(self, valor):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            return True
        return False

    def imprimir(self):
        return (f"Nome: {self.nome}\n"
                f"Agência: {self.agencia}\n"
                f"Conta: {self.conta}\n"
                f"Saldo: R${self.saldo:.2f}")
