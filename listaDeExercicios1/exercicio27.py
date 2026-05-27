#exercicio 27
# Função para cadastrar nome
def cadastrar_nome():
    nome = input("Digite seu nome: ")
    return nome


# Função para cadastrar email
def cadastrar_email():
    email = input("Digite seu email: ")
    return email


# Função para validar idade
def validar_idade():
    idade = int(input("Digite sua idade: "))

    if idade >= 18:
        return "Maior de idade"
    else:
        return "Menor de idade"


# Programa principal
nome = cadastrar_nome()
email = cadastrar_email()
idade = validar_idade()

print("\n--- Cadastro ---")
print("Nome:", nome)
print("Email:", email)
print("Situação:", idade)