# Faça um programa que leia um número qualquer e mostre o seu fatorial.

n = int(input("Digite um número: "))
c = n
f = 1

while True:
    if c == 0:
        break
    f *=c
    c -=1
print(f"O fatorial de {n}! é {f}")


