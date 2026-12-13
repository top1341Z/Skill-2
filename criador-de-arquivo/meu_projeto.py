from pathlib import Path

def criar_arquivo(pasta, nome, conteudo):
    (pasta / nome).write_text(conteudo, encoding='utf-8')
  

    
nome = input('Qual nome você vai escolher para sua pasta?\n').strip()
while nome == '' or '/' in nome or '\\' in nome:
    print('Nome inválido.')
    nome = input('Novamente, qual o nome do projeto?\n').strip()
pasta = Path(nome)

if pasta.exists():
    print(f'Já existe uma pasta {nome} com esse nome.')
    exit()

pasta.mkdir()

conteudo = input(f'E nessa pasta o que você quer escrever no arquivo?\n')

criar_arquivo(pasta, 'notas.txt', conteudo)

print('Pronto criei sua pasta e arquivo .txt dentro dela!')





