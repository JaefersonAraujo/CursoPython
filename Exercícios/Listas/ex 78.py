# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

valor = []

for pos in range(0,5):
    valor.append(int(input(f'Digite um valor para posição {pos+1}: ')))
    
maior = max(valor)
menor = min(valor)

pos_maior = 0
pos_menor = 0

for pos, v in enumerate(valor):
    
    if v == maior:
        pos_maior = pos
    if v == menor:
        pos_menor = pos

print(valor)
print(f'O maior valor é {maior} na posição {pos_maior+1}')
print(f'O menor valor é {menor} na posição {pos_menor+1}')





