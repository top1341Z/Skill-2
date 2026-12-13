


contagem = 5


resposta = input("Quantas vezes a mensagem deve aparecer?\n")
while not resposta.isdigit():
    print('Digite apenas números.')
    resposta = input("Quantas vezes a mensagem deve aparecer?\n")
vezes = int(resposta)


resposta = input('De quanto em quanto tempo ela deve aparecer?\n')
while not resposta.isdigit():
    print('Digite apenas números.')
    resposta = input('De quanto em quanto tempo ela deve aparecer?\n')
tempo = int(resposta)


import time
for numero in range(contagem, 0, -1):
    print(f'Faltam {numero} segundos para terminar a sua bebida.')
    time.sleep(1)

for _ in range(vezes):
    print('Pronto, seu cappuccino italiano está pronto.')
    time.sleep(tempo)
 



                 