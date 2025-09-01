#LISTA DE 5 ALUNOS
colegas_de_turma = ["Mauricio", "Cristian", "Itamar", "David", "Roni"]
#EXIBE NA TELA O PRIMEIRO, SEGUNDO E ULTIMO ELEMENTO DO ARRAY
print("PRIMEIRO ELEMENTO: ", colegas_de_turma[0])
print("TERCEIRO ELEMENTO: ", colegas_de_turma[2])
print("ULTIMO ELEMENTO: ", colegas_de_turma[-1])

#VERIFICA SE O NOME ESCOLHIDO ESTÁ NO ARRAY E EXIBE NA TELA!
nome = str(input('DIGITE UM NOME E IREI VERIFICAR SE ESTA NA LISTA: '))
if nome in colegas_de_turma:
    print(f'{nome} está na lista!.'),
else:
    print(f'{nome} não foi encontrado na lista!.')