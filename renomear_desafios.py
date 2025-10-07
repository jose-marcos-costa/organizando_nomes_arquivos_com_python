from os import rename, listdir
import csv
dicionario = {}
diretorio = './desafios/'
lista_arquivos = listdir(diretorio)
with open('desafios_python_mundo1.csv', 'r') as arquivo:
    leitor_csv = csv.reader(arquivo)
    for linha in leitor_csv:
        auxiliar = linha[0].split('_',maxsplit=1)
        dicionario[auxiliar[0]] = auxiliar[1]
print(dicionario)
for item in lista_arquivos:
    #print(item)
    control = item.split('.')[0]
    if len(control) > 10:
        complemento = control[10:]
        aux = str('desafio' + item[7:10] + '-' + dicionario[item[7:10]] + complemento + '.py')
    else:
        aux = str('desafio' + item[7:10] + '-' + dicionario[item[7:10]] + '.py')
    old_name = diretorio + item
    new_name = diretorio + aux
    rename(old_name, new_name)


