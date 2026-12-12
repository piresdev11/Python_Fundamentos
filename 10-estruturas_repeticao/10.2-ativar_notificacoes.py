resposta = input("Deseja ativar as notificações? (S/N)").strip().upper()

while resposta not in ("S", "N"):
    print("Opção inválida!")
    resposta = input("Deseja ativar as notificações? (S/N)").strip().upper()

print(f"Opção registrada: {resposta}")
