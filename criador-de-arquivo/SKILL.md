---
name: criador-de-arquivo
description: Use quando digitar na conversa a mensagem 'save note'.
---

# Salvador de notas

## Gera uma pasta, arquivo e conteúdo.

### Regras
- Tudo criado deve ficar na pasta onde o terminal está.
- O script nunca deve sobrescrever uma pasta ou arquivo que já existe.
- Nomes de pasta e de arquivo não podem ser vazios nem ter barras.


### O que fazer

 1. Pergunte o nome da pasta a ser criada.
 2. Pergunte o nome do arquivo a ser criado.
 3. Pergunte o que vai querer escrever no arquivo.
 4. Caso aconteça de ter algo que ja existe como o nome(o script confere com exists(), avisa e encerra. Volta para a conversa e pergunta novamente com input.).
 5. Gere um script de python de como fazer tudo desde o inicio do código ate o fim como se a pessoa fosse usar para estudar depois(o script usa pathlib, escreve com encoding='utf-8' e comentarios em português).
 6. Explique o que o script faz antes de o usuário rodá-lo.
 7. Explique como rodar e conferir tudo.