from random import choices, shuffle

n1 = str(input('Digite o primeiro nome: '))
n2 = str(input('Digite o segundo nome: '))
n3 = str(input('Digite o terceiro nome: '))
n4 = str(input('Digite o quarto nome: '))
nomes = [n1, n2, n3, n4]
shuffle(nomes)
print('A ordem da apresentação será:')
print(nomes)


"""
nomes_selecionados = choices(nomes, k=4)
print('A ordem é {}, {}, {} e {}.'.format(nomes_selecionados[0], nomes_selecionados[1], nomes_selecionados[2], nomes_selecionados[3]))

"""
