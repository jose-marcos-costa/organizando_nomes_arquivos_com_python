salario = float(input('Digite o salário: R$ '))
perc_aumento = 15
novo_salario = salario * (1 + perc_aumento/100)
print('Um funcionário que recebia R$ {:.2f}, após o aumento de {:.2f}% passou a ganhar R$ {:.2f}'.format(salario, perc_aumento, novo_salario))
