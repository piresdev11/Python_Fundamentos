# Controle de Lotes
contador = 0

# Primeiro lote de 15 peças recebido
contador +=15

# Segundo lote de 15 peças recebido
contador  +=15

# Terceiro lote de 15 peças recebido
contador  +=15

# 4 peças defeituosas foram descartadas
contador -=4
print(f"Total de Peças Aprovadas: {contador}")