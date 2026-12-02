# Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:

'''A) qual é o total gasto na compra.

B) quantos produtos custam mais de R$1000.

C) qual é o nome do produto mais barato.'''

cont = soma = maior = menor = 0

while True:
    produto = input("Produto: ")
    preco = float(input("Valor R$ "))
    soma += preco
    cont += 1
    
    if preco > 1000:
        maior += 1
    if cont == 1:
        menor = preco
        nome_menor = produto
    else:
        if preco < menor:
            menor = preco
            nome_menor = produto
        

    res = input("Deseja continuar [S/N]").strip().upper()[0]

    if res == "N":
        break

print(f"O total da compra é de R$ {soma:.2f} reais.")
print(f"Temos {maior} produtos acima de R$ 1000 reais.")
print(f"O produto mais barato é o {nome_menor} que custa R${menor}.")






