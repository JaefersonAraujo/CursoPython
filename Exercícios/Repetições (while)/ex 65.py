# Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valores lidos. O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

cont = 0
soma = 0
maior = 0
menor = 0

while True:

    n = int(input("Digite um número: "))

    cont += 1
    soma += n
    
    if cont == 1:
        maior = n
        menor = n
    else:
        if n > maior:
            maior = n

        if n < menor:
            menor = n

    res = input("Deseja continuar [S/N]").strip().upper()
    
    if res == "N":
        break
    
    med = soma/cont

print(f"A média é de {med:.2f}")
print(f"O maior número é {maior} e o menor é {menor}.")






