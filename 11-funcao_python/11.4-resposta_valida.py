def formatar_reais(valor):
    return f" R$ {valor:.2f}".replace(".", ",")

preco_camisa = 59.9
preco_tenis = 199.5

print (f"Preço da Camisa: ", formatar_reais(preco_camisa))
print (f"Preço do Tenis: ", formatar_reais(preco_tenis))