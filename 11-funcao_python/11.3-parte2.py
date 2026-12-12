def calcula_media(nota1, nota2, nota3):
    media_aluno = (nota1 + nota2 + nota3) / 3
    return media_aluno

nome_aluno = input("Digite o nome do aluno: ")
nota_um = float(input("Digite a primeira nota do aluno: "))
nota_dois = float(input("Digite a segunda nota do aluno: "))
nota_tres = float(input("Digite a terceira nota do aluno: "))

media = calcula_media(nota_um, nota_dois, nota_tres)

if media >= 7:
    print(f"A média do aluno {nome_aluno} é {media}.")
    print("Aprovado.")
else:
    print(f"A média do aluno {nome_aluno} é {media}.") 
    print("Reprovado.")   