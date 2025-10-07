import math
from math import sqrt
co = int(input('Digite a medida do Cateto Oposto: '))
ca = int(input('Digite a medida do Cateto Adjacente: '))
hip = math.hypot(co, ca)
print('A hipotenusa do triângulo retângulo de lados {} e {} é {}'.format(co, ca, hip))

"""
hip = sqrt((pow(co, 2) + pow(ca, 2)))
hip = (co ** 2 + ca ** 2) ** (1/2)
hip = math.hypot(co, ca) # Calcula a distância Euclidiana a partir da origem (0, 0)
"""
