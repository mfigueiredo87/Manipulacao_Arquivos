name = input("Digite o nome do aluno: \n")

"""
Arquivos - Modos de operacao:
1-> Modo W - write
2-> Modo A - append (escreve um arquivo porem, todo o conteudo que for salvo, vem sempre no final. )
3-> Modo R - read (leitura)
"""

# Implementacao I
# file = open("dados/names.txt", "a", encoding="utf-8")
# file.write(f"{name}\n")
# file.close()

#Implementacao II
with open("dados/names.txt", "a", encoding="utf-8") as file:
    file.write(f"{name}\n")