# Crie um programa que tenha uma dupla totalmente preenchida com uma contagem por extenso, de zero até vinte. Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.

cont = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte' )

while True:

    num = int(input("Digite um número entre [0 / 20]: "))

    while num < 0 or num > 20:
        num = int(input("Tente novamente com um número válido: "))

    print(f"{cont[num]}")

    res = input("Deseja continuar? [S/N]: ").strip().upper()

    if res == "N":
        break
print("Programa finalizado...")




    

        