# --- Resolução Exercício 2 ---
# --- Idade em Dias --- 

# Solicitando a Idade do usuário
idade_anos = int(input("Digite sua idade em anos: "))

# Convertendo anos em dias e testando variaveis mais complexas
dias_vividos = idade_anos * 365
print(f"Dias em anos normais: {dias_vividos}")

dias_vividos2 = idade_anos * 366
print(f"Dias em ano bissexto: {dias_vividos2}")

# Apresentando os dias vividos ao usuário
print(f"Voce tem {idade_anos} anos e já viveu {dias_vividos} dias em anos normais")
print(f"Voce tem {idade_anos} anos e já viveu {dias_vividos2} dias em anos bissextos")