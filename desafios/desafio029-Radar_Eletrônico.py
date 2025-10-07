velocidade = float(input('Digite a velocidade do carro: '))
limite = 80.0
if velocidade > limite:
    print('MULTADO! Você excedeu o limite permitido que é de {:.0f}Km/h'.format(limite))
    multa = (velocidade - limite) * 7.0
    print('Você deve pagar uma multa de R$ {:.2f}'.format(multa))
print('Tenha um bom dia! Dirija com segurança!')