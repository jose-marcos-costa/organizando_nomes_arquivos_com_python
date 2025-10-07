preco = float(input('Digite o preço do produto: R$ '))
desconto = 10
acrescimo = 8
a_vista = preco * (1 - desconto/100)
a_prazo = preco * (1 + acrescimo/100)
print('O produto à vista tem {}% de desconto, custando R$ {:.2f}'.format(desconto, a_vista))
print('O produto à prazo tem {}% de acréscimo, custando R$ {:.2f}'.format(acrescimo, a_prazo))
