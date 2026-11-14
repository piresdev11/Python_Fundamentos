# Criando as variáveis
total_lote = 255
OPERADORES = 4

# Calculando a quantidade por operador e a sobra de componentes
componentes_inteiros = total_lote // OPERADORES
componentes_restantes = total_lote % OPERADORES

# Apresentando o resultado ao operador
print(f"Cada operador vai processar  {componentes_inteiros} componentes inteiros e {componentes_restantes} componentes restarão no lote de sobra")
