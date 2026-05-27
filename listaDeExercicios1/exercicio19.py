#exercicio 19
pares = 0

for i in range(1, 11):
    numero = int(input(f"Digite o {i}º número: "))

    if numero % 2 == 0:
        pares += 1

print(f"Quantidade de números pares: {pares}")