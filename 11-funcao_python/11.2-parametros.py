def saudar_aluno(nome,curso):
    print(f"Olá, {nome}! Seja bem vindo ao curso de {curso}.")

nome = input("Qual o nome do aluno? ")
curso = input("Qual o nome do curso? ")

saudar_aluno(nome,curso)
saudar_aluno("Lucas", "Python Básico")
saudar_aluno("Beatriz", "Inteligencia Artificial")