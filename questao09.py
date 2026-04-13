texto = input("Digite uma string: ").lower()
vogais = "aeiou"
contador = sum(1 for letra in texto if letra in vogais)
print("Vogais:", contador)