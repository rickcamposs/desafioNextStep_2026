n = int(input("Digite um número: "))
primo = True

if n <= 1:
    primo = False
else:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            primo = False
            break

print("Primo" if primo else "Não primo")