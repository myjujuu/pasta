#exercicio 17
tickets = ["Erro no sistema", "Problema na rede", "Atualização pendente"]

print("Tickets atuais:")
for ticket in tickets:
    print(ticket)

concluido = input("Digite o ticket concluído: ")

if concluido in tickets:
    tickets.remove(concluido)
    print("Ticket removido com sucesso!")
else:
    print("Ticket não encontrado.")

print("Lista atualizada de tickets:")
for ticket in tickets:
    print(ticket)