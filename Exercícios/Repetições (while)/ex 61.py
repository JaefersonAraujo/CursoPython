# lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos da progressão usando a estrutura while.

print("-=" * 10)
print("Gerando uma PA")
print("-=" * 10)

while True:
    n = int(input("Primeiro termo: "))
    r = int(input("Razão: "))

    termo = n
    cont = 1

    while cont <= 10:
        print(f"{termo} -> ", end="")
        termo += r
        cont += 1

    print("FIM")

    res = input("Deseja gerar outra PA (S/N)? ").strip().upper()

    if res == "N":
        break

print("Fim do programa!")
    

