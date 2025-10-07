distancia = float(input('Digite a distância da sua viagem (Km): '))
preco = distancia * 0.5 if distancia <= 200 else distancia * 0.45
print('O preço da passagem é R$ {:.2f}'.format(preco))

"""
# Eu
if distancia <= 200.0:
    preco = 0.5 * distancia
else:
    preco = 0.45 * distancia

# Guanabara
preco = 0.5 * distancia if distancia <= 200 else preco = 0.45 * distancia
"""