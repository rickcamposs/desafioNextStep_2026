numeros = list(map(int, input("Digite os números: ").split()))

pares = [n for n in numeros if n % 2 == 0]
print(pares)