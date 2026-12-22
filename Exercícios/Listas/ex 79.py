# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. No final, serão exibidos todos os valores únicos digitados, em ordem crescente.

num = []

while True:

    valor = (int(input("Digite valor: ")))

    if valor not in num:
        num.append(valor)
        print('Valor adicionado com sucesso...')
    else:
        print('Esse número já existe na lista.')

    res = input('Deseja continuar? [S/N]').strip().upper()

    if res == "N":
        break

num.sort()
print(f'Os números digitados foram {num}')

