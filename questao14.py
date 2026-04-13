numeros = list(map(int, input("Digite os números separados por espaço: ").split()))
valor = int(input("Valor a buscar: "))

if valor in numeros:
    print("Encontrado")
else:
    print("Não encontrado")