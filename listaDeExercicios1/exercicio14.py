#exercicio 14
usuarios = []

for i in range(5):
    nome = input("Digite o nome do usuário: ")
    usuarios.append(nome)

print("Usuários cadastrados:")

for usuario in usuarios:
    print(usuario)