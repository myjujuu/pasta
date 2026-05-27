#exercicio 28
alunos = []

# Cadastro dos alunos
for i in range(5):
    nome = input(f"Digite o nome do aluno {i+1}: ")
    nota = float(input(f"Digite a nota de {nome}: "))

    alunos.append([nome, nota])

# Exibindo aprovados
print("\n--- Alunos aprovados ---")

for aluno in alunos:
    nome = aluno[0]
    nota = aluno[1]

    if nota >= 7:
        print(f"{nome} foi aprovado com nota {nota}")