#exercicio 22
assentos = []

for i in range(5):
    linha = []
    for j in range(5):
        linha.append("L")  # L = Livre
    assentos.append(linha)

# Mostrar assentos
print("Mapa de assentos:")
for linha in assentos:
    print(linha)

# Escolha do usuário
linha = int(input("Escolha a linha (0 a 4): "))
coluna = int(input("Escolha a coluna (0 a 4): "))

# Reservando assento
if assentos[linha][coluna] == "L":
    assentos[linha][coluna] = "O"  # O = Ocupado
    print("Assento reservado com sucesso!")
else:
    print("Assento já está ocupado!")

# Mostrar mapa atualizado
print("\nMapa atualizado:")
for linha in assentos:
    print(linha)