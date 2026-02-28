class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado!")

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente!")
        else:
            self.saldo -= valor
            print("Saque realizado!")

    def ver_saldo(self):
        print(f"Saldo atual: R$ {self.saldo:.2f}")


# Criando conta
titular = input("Informe o titular: ")
saldo = float(input("Informe o saldo inicial: "))
conta = ContaBancaria(titular, saldo)

# Menu
while True:
    print("\n--- MENU ---")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Ver saldo")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = float(input("Valor para depositar: "))
        conta.depositar(valor)

    elif opcao == "2":
        valor = float(input("Valor para sacar: "))
        conta.sacar(valor)

    elif opcao == "3":
        conta.ver_saldo()

    elif opcao == "4":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")
