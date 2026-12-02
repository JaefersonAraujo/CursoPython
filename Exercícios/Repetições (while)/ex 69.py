# Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa deverá perguntar se o usuário quer ou não continuar. No final, mostre:

'''A) quantas pessoas tem mais de 18 anos.

B) quantos homens foram cadastrados.

C) quantas mulheres tem menos de 20 anos.'''

cont18 = homens = mulheres20 = soma = 0

print('=' * 15)
print(" Cadastro de Pessoas ")
print('=' * 15)

while True:
    idade = int(input("Idade: "))
    sexo = input("Sexo: [M/F]. ").strip().upper()[0]

    if idade >= 18 :
        cont18 +=1
        
    if sexo == "M":
        homens +=1
        
    if sexo == "F" and idade < 20:
        mulheres20 +=1
        

    res = input("Deseja continuar? [S/N]. ").strip().upper()[0]

    if res == "N":
        break
print(f"Foram cadastrados {cont18} pessoas com mais de 18 anos.")
print(f"Temos {homens} homens no cadastro. ")
print(f"Foram cadastradas {mulheres20} mulheres com idade menor que 20 anos.")




