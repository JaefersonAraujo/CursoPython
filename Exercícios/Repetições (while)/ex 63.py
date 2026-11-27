# Escreva um programa que leia um número N inteiro qualquer e mostre na tela os N primeiros elementos de uma Sequência de Fibonacci. 

print("~" * 25)
print("Sequência de Fibonacci.")
print("~" * 25)

while True:

    a = 0 # número atual
    b = 1 # próximo número
    cont = 0
    n = int(input("Qunatos termos deseja mostrar?  "))
    
    while cont < n:
        print(f"{a} -> ", end='')
        proximo = a + b
        a = b
        b = proximo
        cont +=1
    print("Pausa")

    res = input("\nDeseja continuar S / N ").strip().upper()

    if res == "N":
        print("Programa finalizado...")
        break
    




