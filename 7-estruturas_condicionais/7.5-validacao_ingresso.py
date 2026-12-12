tem_ingresso = False
tem_documento = False

# Dupla validação com operador and
if tem_ingresso and tem_documento:
    print("Entrada liberada no Show.")
else:
    print("Entrada Negada.")

# Com IF ANINHADO
if tem_ingresso:
    if tem_documento:
        print("Entrada Liberada! Bom Show!")
    else:
        print("Apresente um documento com foto para entrar")

else:
    print("Voce precisa comprar o ingresso primeiro!")