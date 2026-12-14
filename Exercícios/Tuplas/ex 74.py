# Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla. Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.

from random import randint

while True:

    sort = (randint(1,10), randint(1,10), randint(1,10), randint(1,10), randint(1,10))

    print('Os número sorteados são:')
    print('-=' * 20)

    for cont in range(0,5):
        print(sort[cont])

    print(f"O maior valor é {max(sort)}")
    print(f"O menor valor é {min(sort)}")
    print('-=' * 20)

    res = input('Deseja realizar um novo sorteio? [S/N] ').strip().upper()

    if res == 'N':
        break
print('Programa encerrado.')



    
