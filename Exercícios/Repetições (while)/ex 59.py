# Crie um programa que leia dois valores e mostre um menu na tela:

#[ 1 ] somar

#[ 2 ] multiplicar

#[ 3 ] maior

#[ 4 ] novos números

#[ 5 ] sair do programa

#Seu programa deverá realizar a operação solicitada em cada caso.



n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro número: "))

while True: 
    print("-=" * 10, "MENU", "-=" * 10)
    print('''
[1] Somar
[2] Multiplicar
[3] Maior
[4] Novos números
[5] Sair do programa                 
''')

    op = int(input("Escolha uma opção:"))

    if op == 1:
        soma = n1 + n2
        print(f"{n1} + {n2} = {soma}")
    elif op == 2:
        multi = n1 * n2
        print(f"{n1} x {n2} = {multi}")
    elif op == 3:
        if n1 > n2:
            print(f"{n1} é maior que {n2} ")
        elif n2 > n1:
            print(f"{n2} é maior que {n1}")
        else:
            print("Os valores são iguais.")
    elif op == 4:
        n1 = int(input("Digite um número: "))
        n2 = int(input("Digite outro número: "))
    elif op == 5:
        print("Programa Finalizado...")
        break
    else:
        print("Número incorreto, escolha novamente um número do menu.")

    










