
nao = 'n'
sim = 's'

estudante = input('você é estudante? s/n: ')
idade = int(input('Qual é sua idade? '))
valor = float(input('Qual o valor do ingresso?'))

trinta = valor - (valor * 30/100)
vinte = valor - (valor * 20/100)

if estudante in sim and idade > 60:
    print(  'com seu cupom de 30% o valor vai de R${} para R${}'.format(valor, vinte, trinta))
elif idade <=12 or idade >= 60:
    print('Com seu cupom de 30%, o valor vai de R${} para R${}'.format(valor, trinta))
elif estudante in sim:
    print('Com seu cupom de 20%, o valor de R${} para R${}'.format(valor, vinte))
else:
    print('Seu cupom, o valor do ingresso mantém R${}!'.format(valor))