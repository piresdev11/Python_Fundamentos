# Solicitando o cpf ao usuário
cpf = input("Digite seu CPF: ")

# Realizando a remoção do . e - e armazenando o CPF limpo

cpf_limpo = cpf.replace(".", "").replace("-","")

# Apresentando resultados do CPF limpo
print (f"CPF Limpo: {cpf_limpo}")