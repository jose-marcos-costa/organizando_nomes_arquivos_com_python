cidade = str(input('Digite o nome da sua cidade: ')).strip()
aux = 'SANTO' in cidade.upper().split()[0]
print(aux)

"""
print(cidade[:5].upper() == 'SANTO')
"""