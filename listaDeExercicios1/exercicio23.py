#exercicio 23
usuario_correto = "admin"
senha_correta = "1234"

tentativas = 0

while tentativas < 3:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("Login realizado com sucesso!")
        break
    else:
        tentativas += 1
        print("Usuário ou senha incorretos!")

if tentativas == 3:
    print("Conta bloqueada")