# Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo.


while True:
    n = int(input("Qual tabuada voçê quer ver? "))
    print("-=" * 15)

    if n < 0:
        print("Programa Finalizado.")
        break

    for c in range(1,11):
        print(f"{n} x {c} = {n * c} ")
        print("-=" * 15)

        



    



