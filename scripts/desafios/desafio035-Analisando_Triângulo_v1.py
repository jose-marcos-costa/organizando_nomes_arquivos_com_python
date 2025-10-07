print('-=-'*10)
print('ANALISADOR DE TRIÂNGULOS')
print('-=-'*10)
a = int(input('Digite o comprimento do segmento de reta a: '))
b = int(input('Digite o comprimento do segmento de reta b: '))
c = int(input('Digite o compirmento do segmento de reta c: '))
if (a + b > c) and (a + c > b) and (b + c > a):
    print('SIM! Podem formar um triãngulo!')
else:
    print('NÃO! Não podem formar um triãngulo!')