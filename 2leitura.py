#fazer a leitura do arquivo de texto *names.txt
"""
Arquivos - Modos de operacao:
1-> Modo W - write
2-> Modo A - append (escreve um arquivo porem, todo o conteudo que for salvo, vem sempre no final. )
3-> Modo R - read (leitura)
"""

with open("dados/names.txt", "r", encoding="utf-8") as file:
    # print(file.read())
    # outra forma é usando for
    for line in file:
        print(f"Ola, {line.rstrip()}")
