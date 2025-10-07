medida = float(input('Insira a medida em metros: '))
km = medida / 1000
hm = medida / 100
dam = medida / 10
dm = medida * 10
cm = medida * 100
mm = medida * 1000
print('Medidas equivalentes para {} m:\n'.format(medida))
print('{} m = {} Km'.format(medida, km))
print('{} m = {} hm'.format(medida, hm))
print('{} m = {} dam'.format(medida, dam))
print('{} m = {} dm'.format(medida, dm))
print('{} m = {} cm'.format(medida, cm))
print('{} m = {} mm'.format(medida, mm))

