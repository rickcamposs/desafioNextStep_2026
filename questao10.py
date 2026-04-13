n = int(input("Quantidade de números: "))
numeros = []

for _ in range(n):
    numeros.append(int(input()))

print("Soma:", sum(numeros))