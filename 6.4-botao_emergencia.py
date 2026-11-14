# Situação do botão nao pressionado
emergencia_pressionada = True

# Liberação do funcionamento da máquina
maquina_liberada = not emergencia_pressionada
print(f"Emergencia pressionada? {emergencia_pressionada}")
print(f"A máquina pode rodar? {maquina_liberada}")