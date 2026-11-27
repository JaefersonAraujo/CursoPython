# Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag).

cont = 0
soma = 0

while True:

    n = int(input("Digite um número: "))
    print("Para encerrar, digite 999.")
    print("-=" * 20)

    if n == 999:
        break

    cont += 1
    soma += n

print(f"Foram digitados {cont} números.")
print(f"A soma dos números foi {soma}.")



    