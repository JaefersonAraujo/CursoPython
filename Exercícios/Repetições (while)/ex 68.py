# Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint

cont = soma = 0

print("{ Jogo do Par ou Ímpar }")

while True:
    jogador = int(input("Escolha um número entre 0 e 10: "))
    escolha = input("Escolha [P/I] ").strip().upper()
    pc = randint(0,10)

    soma = jogador + pc

    if soma % 2 == 0:
        print(f"Voçê jogou {jogador} e o computador jogou {pc} = {soma} par")
    else:
        print(f"Voçê jogou {jogador} e o computador jogou {pc} = {soma} ímpar")

    if escolha == "P" and soma % 2 == 0 or escolha == "I" and soma % 2 != 0:
        print("Voçê venceu!!")
        cont += 1
    else:
        print("Game Over...Voçê perdeu")
        break

print(f"Você ganhou {cont} vezes.")



    




