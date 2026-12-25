#  Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.

valor = []
par = []
impar = []

while True:
    valor.append(int(input('Digete valor: ')))
    
    res = input('Deseja continuar? [S/N] ').strip().upper()
    if res == 'N':
        break

for c in valor:
    if c % 2 == 0:
        par.append(c)
    else:
        impar.append(c)

valor.sort()
print(f'Lista completa: {valor}')
par.sort()
print(f'Lista de números pares: {par}')
impar.sort()
print(f'Lista de números ímpares: {impar}')




