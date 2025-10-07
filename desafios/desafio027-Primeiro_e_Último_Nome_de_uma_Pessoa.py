nome = str(input('Digite o nome completo: ')).strip()
dividido = nome.split()
primeiro = dividido[0]
ultimo = dividido[len(dividido)-1]

print('Primeiro: {}'.format(primeiro))
print('Último: {}'.format(ultimo))