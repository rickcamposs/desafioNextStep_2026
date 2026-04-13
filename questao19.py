valor = int(input("Digite o valor: "))

cedulas = [100, 50, 20, 10, 5, 2, 1]

for c in cedulas:
    qtd = valor // d
    if qtd > 0:
        print(f"{qtd} nota(s) de {d}")
    valor %= d