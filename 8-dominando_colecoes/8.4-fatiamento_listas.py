# Criando a lista de dias
dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"]

dias_uteis = dias[0:5] # Pega dos indíces 0 a 4 (Seg a Sex)
fim_semana = dias [5: ] # Do indíce 5 até o final da lista (Sab e Dom)
primeiros_tres = dias [:3] # Do início até o indíce 2 (Seg a Qua)

print( "Dias úteis: ", dias_uteis)
print( "Fim de Semana", fim_semana)
print( "Primeiros tres dias:", primeiros_tres)