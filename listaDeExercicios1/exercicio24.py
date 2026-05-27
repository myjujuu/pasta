#exercicio 24
notas = []

# Recebendo notas
for i in range(10):
    nota = float(input(f"Digite a nota do aluno {i+1}: "))
    notas.append(nota)

# Ordem crescente
crescente = sorted(notas)

# Ordem decrescente
decrescente = sorted(notas, reverse=True)

print("\nNotas em ordem crescente:")
print(crescente)

print("\nNotas em ordem decrescente:")
print(decrescente)