# Carregado os logs do sistema
log_sistema = "Erro: Falha de comunicação no sensor crítico 04"

# Verifica se a palavra "Erro" está presente no log
tem_erro = "Erro" in log_sistema
print(f"Falha detectada no log? {tem_erro}")

sem_critico = "crítico" not in log_sistema
print(f"Sem nível crítico? {sem_critico}")