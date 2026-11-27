# Melhorando o desafio 61 perguntando para o usuário se ele quer mostrar mais alguns termos. O programa encerrará quando ele disser que quer mostrar 0 termos.

n = int(input("Primeiro termo: "))
r = int(input("Razão: "))
termo = n
cont = 1

while True:
    
    while cont <= 10:
        print(f"{termo}->", end='')
        termo += r
        cont += 1
    print("pausa")

    res = int(input("Deseja mostrar mais algum termo? ")) 
    

    if res == 0:
         break

    c = 0

    while c < res:
        print(f"{termo}->", end='')
        termo += r
        c += 1
    
print("Fim do programa..")

    
        
    