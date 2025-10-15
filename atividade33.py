valor = int(input("Digite o valor que deseja sacar: "))

if valor % 10 == 0:
    print("Saque autorizado.")
else:
    print("Valor inválido para saque.")