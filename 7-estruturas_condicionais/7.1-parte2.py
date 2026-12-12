temperatura_motor = float(input('Digite a temperatura do motor: '))
alerta = temperatura_motor > 85.0

# Checagem Simples
if alerta:
    print("ALERTA: Motor operando acima da temperatura limite!")
    print("Ligue o sistema de refrigeração secundário.")
print( "Monitoramento concluído.")
