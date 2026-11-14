nome = "pires"
curso = "fundamentos python"
preco = 49.9
codigo_peca = 7

print(f"Aluno: {nome.title()} | Curso: {curso.title()}")
print(f"Aluno: {nome} | curso {curso.title()}")


print(f"Valor original (ponto): R$ {preco:.2f}".replace(".",","))