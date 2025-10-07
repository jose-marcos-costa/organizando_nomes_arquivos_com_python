salario = float(input('Digite o salário: R$ '))
if salario <= 1250.0:
    aumento = salario * (1 + 15/100)
else:
    aumento = salario * (1 + 10/100)
print('Quem ganhava R$ {:.2f} passar a ganhar R$ {:.2f}'.format(salario, aumento))