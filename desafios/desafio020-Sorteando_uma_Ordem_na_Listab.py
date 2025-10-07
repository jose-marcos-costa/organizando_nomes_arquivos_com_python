from random import randint
nomes = ['', '', '', '']
aux = []
nomes[0] = input('Digite o primeiro nome: ')
nomes[1] = input('Digite o segundo nome: ')
nomes[2] = input('Digite o terceiro nome: ')
nomes[3] = input('Digite o quarto nome: ')
print('{}'.format(nomes))

primeiro = randint(0, (len(nomes)-1))
aux.append(nomes[primeiro])
print('{}'.format(aux))
del nomes[primeiro]

segundo = randint(0, (len(nomes)-1))
aux.append(nomes[segundo])
print('{}'.format(aux))
del nomes[segundo]

terceiro = randint(0, (len(nomes)-1))
aux.append(nomes[terceiro])
print('{}'.format(aux))
del nomes[terceiro]

aux.append(nomes[0])
print('{}'.format(aux))
print('O(A) primeiro(a) a apresentar é: {}'.format(aux[0]))
print('O(A) segundo(a) a apresentar é: {}'.format(aux[1]))
print('O(A) terceiro(a) a apresentar é: {}'.format(aux[2]))
print('O(A) quarto(a) a apresentar é: {}'.format(aux[3]))