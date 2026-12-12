
usuario = (input("Digite seu usuário: ").lower().strip())
if usuario == "aluno":
    senha = input("Digite sua senha: ")
    if senha == "1234":
        print("Acesso Permitido.")
    else:
        print("Senha Incorreta.")
else:
    print("Usuário não encontrado.")