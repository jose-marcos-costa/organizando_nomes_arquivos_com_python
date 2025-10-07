import math
angulo_graus = float(input('Digite um ângulo em graus: '))
angulo_radiano = math.radians(angulo_graus) # Função que converte o ângulo para radianos
seno = math.sin(angulo_radiano)
cosseno = math.cos(angulo_radiano)
tangente = math.tan(angulo_radiano)
print('O seno do ângulo {:.2f} é {:.2f}'.format(angulo_graus, seno))
print('O cosseno do ângulo {:.2f} é {:.2f}'.format(angulo_graus, cosseno))
print('A tangente do ângulo {:.2f} é {:.2f}'.format(angulo_graus, tangente))

"""
pi = math.pi
angulo_radiano = angulo_graus * (pi/180)

"""