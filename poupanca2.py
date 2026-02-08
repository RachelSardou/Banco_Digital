from conta2 import Conta

class Poupanca(Conta):
    def __init__(self, nome, agencia, conta, saldo=0.0, aniversario=0):
        super().__init__(nome, agencia, conta, saldo)
        self.aniversario = aniversario

    def imprimir(self):
        return super().imprimir() + f"\nAniversário: dia {self.aniversario}"
