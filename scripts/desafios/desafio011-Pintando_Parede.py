largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))
cobertura = 2.0
area = largura * altura
qtd_tinta = area / cobertura
print('A área da parede é {} m² e será(ão) necessário(s) {} litro(s) de tinta'.format(area, qtd_tinta))
