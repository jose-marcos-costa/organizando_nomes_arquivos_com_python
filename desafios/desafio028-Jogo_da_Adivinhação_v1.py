from random import randint
from time import sleep
print('-=--' * 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=--' * 20)
num_computer = randint(0, 5)
num_user = int(input('Em qual número em pensei? '))
print('PROCESSANDO...')
sleep(3)
if num_computer == num_user:
    print('PARABÉNS! Você conseguiu me vencer!')
else:
    print('GANHEI! eu pensei no número {} e não no {}!'.format(num_computer, num_user))


