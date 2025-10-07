a = input('Digite algo: ')
print('O tipo primitivo desse valor é {}\nSó tem espaços? {}\nÉ um número? {}\nÉ alfabético? {}\nÉ alfanumérico? {}\nEstão em maiúsculas? {}\nEstão em minúsculas? {}\nEstá capitalizado? {}'.format(type(a), a.isspace(), a.isnumeric(), a.isalpha(), a.isalnum(), a.isupper(), a.islower(), a.istitle()))
