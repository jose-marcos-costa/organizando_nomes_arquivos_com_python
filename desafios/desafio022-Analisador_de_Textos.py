nome = str(input('Digite o nome completo: ')).strip() # O Metodo strip() tira dos espaços do começo e do final
num_letras = len(nome) - nome.count(' ')
prim_nome = len(nome.split()[0])
print('Nome completo com todas as letras maíusculas: {}'.format(nome.upper()))
print('Nome completo com todas as letras minúsculas: {}'.format(nome.lower()))
print('O nome tem {} letras'.format(num_letras))
print('O primeiro nome tem {} letras'.format(nome.find(' ')))

"""
print('O primeiro nome tem {} letras'.format(prim_nome))
print('O primeiro nome tem {} letras'.format(nome.find(' ')))
"""