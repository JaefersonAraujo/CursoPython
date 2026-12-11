# Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:

'''a) Os 5 primeiros times.

b) Os últimos 4 colocados.

c) Times em ordem alfabética.

d) Em que posição está o time da Chapecoense.'''

print("Brasileirão 2026")

time = ('flamengo', 'palmeiras', 'cruzeiro', 'fluminense', 'bahia', 'atletico-PR', 'santos', 'bragantino', 'vasco', 'atletico-MG', 'são paulo', 'corinthians', 'coritiba', 'vitória', 'mirassol', 'grêmio', 'botafogo', 'internacional', 'remo', 'chapecoense')

print(f"Lista de times: {time}")
print('-=' * 25)
print(f'Os cincos primeiros são: {time[0:5]}')
print('-=' * 25)
print(f'Os quatros últimos são: {time[-4:]}')
print('-=' * 25)
print(f'Os times em ordem alfabética: {sorted(time)}')
print('-=' * 25)
print(f"A chapecoense está na {time.index('chapecoense') + 1}ª posição.")


