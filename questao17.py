import random

numero = random.randint(1, 10)

while True:
    palpite = int(input("Adivinhe (1 a 10): "))
    
    if palpite == numero:
        print("Acertou!")
        break
    else:
        print("Errou, tente novamente.")