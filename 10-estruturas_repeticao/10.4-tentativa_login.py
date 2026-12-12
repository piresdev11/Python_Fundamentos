print(" --- TENTATIVA DE LOGIN (Máx. 3 tentativas) --- ")
tentativas = 0

while True:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == "python123":
        print("Acesso Liberado.")
        break # Sai do laço imediatamente

    if tentativas == 3:
       print("Conta bloqueada por excesso de tentativas!")
       print("Redefina sua senha em nosso site.")
       break # Sai do laço porque esgotou as tentativas
       
    print(f"Senha incorreta! Tentativas Restantes: {3 - tentativas}")
    