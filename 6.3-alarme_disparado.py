# Definindo os valores das variáveis
temperatura_critica = False
pressao_critica = False

# Realizando a checagem dos sensores
alarme_disparado = temperatura_critica or pressao_critica

# Apresentando resultado/disparo
print(f"Alarme Ativado: {alarme_disparado}")