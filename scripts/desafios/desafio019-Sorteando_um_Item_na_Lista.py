from random import choice, randint
nomes = ['', '', '', '']
nomes[0] = str(input('Digite o nome do 1º aluno(a): '))
nomes[1] = str(input('Digite o nome do 2º aluno(a): '))
nomes[2] = str(input('Digite o nome do 3º aluno(a): '))
nomes[3] = str(input('Digite o nome do 4º aluno(a): '))
print('O(A) escolhido(a) foi {}'.format(nomes[randint(0, 3)]))


"""
print('O(A) escolhido(a) foi {}'.format(nomes[randint(0, 3)]))
print("O(A) aluno(a) escolhido(a) foi: {}".format(choice(nomes)))print("O(A) aluno(a) escolhido(a) foi: {}".format(choice(nomes)))
"""