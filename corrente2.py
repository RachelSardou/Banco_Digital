from conta2 import Conta

class Corrente(Conta):
    def __init__(self, nome, agencia, conta, saldo=0.0, limite=0.0):
        super().__init__(nome, agencia, conta, saldo)
        self.limite = limite

    def sacar(self, valor):
        if valor > 0 and valor <= (self.saldo + self.limite):
            self.saldo -= valor
            return True
        return False

    def imprimir(self):
        return super().imprimir() + f"\nLimite: R${self.limite:.2f}"
