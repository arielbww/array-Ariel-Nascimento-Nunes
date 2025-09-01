#array-Ariel-Nascimento-Nunes

No meu código eu criei uma lista com 5 elementos chamada colegas_de_turma, e nessa lista contém 5 nomes

```python
colegas_de_turma = ["Mauricio", "Cristian", "Itamar", "David", "Roni"]
```
Logo em seguida usei 3 prints para exibir na tela os nomes do primeiro, segundo e ultimo elemento do array

```python
#EXIBE NA TELA O PRIMEIRO, SEGUNDO E ULTIMO ELEMENTO DO ARRAY
print("PRIMEIRO ELEMENTO: ", colegas_de_turma[0]) #PRIMEIRO ELEMENTO [0], o INDICE 0 é sempre o primeiro!
print("SEGUNDO ELEMENTO: ", colegas_de_turma[2]) #TERCEIRO ELEMENTO [2]
print("TERCEIRO ELEMENTP: ", colegas_de_turma[-1]) #ULTIMO ELEMENTO [-1], o -1 representa o último elemento do array!
```

DEPOIS, CRIEI UMA VARIAVEL CHAMADA NOME, QUE RECEBE UM NOME DADO PELO USUÁRIO

```python
nome = str(input('DIGITE UM NOME E IREI VERIFICAR SE ESTA NA LISTA: '))
```

E POR ULTIMO, UTILIZEI UM IF, PARA VERIFICAR SE O NOME DADO PELO USUÁRIO ESTÁ NO ARRAY CHAMADO colegas_de_turma, se estiver, então exibe com
um print: 'nome ESTÁ NA LISTA!.', e se não estiver, exibe: 'nome não foi encontrado na lista!.

```phython
if nome in colegas_de_turma:
    print(f'{nome} está na lista!.'),
else:
    print(f'{nome} não foi encontrado na lista!.')
``
