# Crie um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.

palavras = ('Aprender', 'Python', 'Programa', 'Computador', 'Curso')
vogais = ''

for p in palavras:
    vogais = ''
    for letras in p.lower():
        if letras in 'aeiou':
            vogais += letras + ' '

    print(f"Na palavra {p} temos as seguintes vogais {vogais}")
