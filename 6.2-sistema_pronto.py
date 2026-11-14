# Criando os status dos sensores
grade_fechada = False
emergencia_desativada = False

# Ambas precisam ser True para liberar o sistema
sistema_pronto = grade_fechada and emergencia_desativada
print(f"Sistema liberado: {sistema_pronto}")