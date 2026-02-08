import database as db
from corrente2 import Corrente
from poupanca2 import Poupanca

def menu():
    while True:
        print("\n===== MENU BANCÁRIO =====")
        print("1 - Criar Conta Corrente")
        print("2 - Criar Conta Poupança")
        print("3 - Depositar")
        print("4 - Sacar")
        print("5 - Imprimir Dados da Conta")
        print("6 - Listar Todas as Contas")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            nome = input("Nome do titular: ")
            agencia = int(input("Agência: "))
            numero = int(input("Número da conta: "))
            saldo = float(input("Saldo inicial: "))
            limite = float(input("Limite da conta: "))
            db.criar_conta(nome, agencia, numero, saldo, "corrente", limite=limite)
            print("Conta Corrente criada com sucesso!")

        elif opcao == '2':
            nome = input("Nome do titular: ")
            agencia = int(input("Agência: "))
            numero = int(input("Número da conta: "))
            saldo = float(input("Saldo inicial: "))
            aniversario = int(input("Dia do aniversário da conta: "))
            db.criar_conta(nome, agencia, numero, saldo, "poupanca", aniversario=aniversario)
            print("Conta Poupança criada com sucesso!")

        elif opcao == '3':
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do depósito: "))
            conta = db.buscar_conta(numero)
            if conta:
                novo_saldo = conta["saldo"] + valor
                db.atualizar_saldo(numero, novo_saldo)
                print("Depósito realizado com sucesso!")
            else:
                print("Conta não encontrada.")

        elif opcao == '4':
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do saque: "))
            conta = db.buscar_conta(numero)
            if conta:
                limite = conta.get("limite", 0)
                tipo = conta["tipo"]
                saldo_disponivel = conta["saldo"] + (limite if tipo == "corrente" else 0)

                if valor <= saldo_disponivel:
                    novo_saldo = conta["saldo"] - valor
                    db.atualizar_saldo(numero, novo_saldo)
                    print("Saque realizado com sucesso!")
                else:
                    print("Saldo insuficiente.")
            else:
                print("Conta não encontrada.")

        elif opcao == '5':
            numero = int(input("Número da conta: "))
            conta = db.buscar_conta(numero)
            if conta:
                print("\n--- Dados da Conta ---")
                for k, v in conta.items():
                    print(f"{k.capitalize()}: {v}")
            else:
                print("Conta não encontrada.")

        elif opcao == '6':
            contas = db.listar_contas()
            if not contas:
                print("Nenhuma conta cadastrada.")
            else:
                print("\n=== LISTA DE CONTAS ===")
                for c in contas:
                    print(f"{c['tipo'].capitalize()} - {c['nome']} - Conta: {c['numero']} - Saldo: R${c['saldo']:.2f}")

        elif opcao == '0':
            print("Saindo... Obrigado por usar nosso sistema bancário!")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
