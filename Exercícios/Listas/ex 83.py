# Crie um programa onde o usuário digite uma expressão qualquer que use parênteses. Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.

expr = input('Digite uma expressão: ')
cont = 0

for c in expr:
    if c == '(':
        cont += 1
    elif c == ')':
        cont -= 1

    if cont < 0:
        break

if cont == 0:
    print('Sua expressão está correta.')
else:
    print('Sua expressão está incorreta.')
    