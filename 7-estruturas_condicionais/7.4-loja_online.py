# Solicitando o saldo disponível e o total da compra ao usuário
saldo_conta = float(input("Digite o saldo disponivel na conta: R$ "))
valor_compra = float(input("Digite o valor total da compra: R$ "))

# Primeiro nível de checagem: O saldo é suficiente?
if saldo_conta >= valor_compra:
    print("Pagamento aprovado")

    # Segundo nível de checagem: frete grátis acima de R$ 100,00
    if valor_compra >= 100:
        print("Parabéns! Sua compra atingiu R$ 100,00 - voce ganhou frete grátis!")

    else:
        print("Taxa de frete padrão: R$ 15,00")

else:
    diferença = valor_compra - saldo_conta
    diferença_br = f"{diferença:.2f}".replace(".", ",")
    print(f"Transação Recusada: Saldo Insuficiente. Faltam R$ {diferença_br}")