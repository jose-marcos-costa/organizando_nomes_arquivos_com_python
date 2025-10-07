saldo = float(input('Digite o saldo na carteira? R$ '))
qtd_dolares = saldo / 3.27
print('Com R$ {:.2f} é possível comprar US$ {:.2f}'.format(saldo, qtd_dolares))
