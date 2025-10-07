frase = str(input('Digite uma frase: ')).strip().upper()
print("A letra 'A' aparece {} vez(es)!".format(frase.count('A')))
print("A letra 'A' aparece pela primeira vez na {}ª posição".format(frase.find('A') + 1))
# print(frase.rfind('A'))
print("A letra 'A' aparece pela na última vez na {}ª posição".format(frase.rfind('A') + 1))


