# Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:

'''A) Quantas vezes apareceu o valor 9.

B) Em que posição foi digitado o primeiro valor 3.

C) Quais foram os números pares.'''

valores = (int(input("Primeiro valor: ")), int(input("Segundo valor: ")), int(input("Terceiro valor: ")), int(input("Quarto valor: ")))

print(f"O número 9 aparece {valores.count(9)} vezes.")

if 3 in valores:
    print(f"O número 3 está na {valores.index(3)+1}ª posição ")
else:
     print('O número 3 não foi digitado.')

print('Os valores pares digitados foram ', end='')

for c in valores:
    if c % 2 == 0:
            print(c, end=' ')
            







