
import time
print('Começou o preparo...')
time.sleep(3)
print('O tempo passa e parecem decadas mas no final... foram apenas mais uma dezena de segundos.')
for segundos in range(10, 0, -1):
    print(f'Faltam {segundos} segundos')
    time.sleep(1)

print('E finalmente depois de mais uma eternidade o café ficou pronto!')
