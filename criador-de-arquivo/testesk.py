from pathlib import Path

pasta = Path('meu_projeto') 
pasta.mkdir(exist_ok=True)

arquivo = pasta / 'ola.txt  '
arquivo.write_text('Oi, eu sou o Heitor\n', encoding='utf-8')

print(arquivo.exists())
print(arquivo.read_text(encoding='utf-8'))
