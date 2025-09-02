from funcoes import *

while True:
    x = int(input("Escolha a opção que deseja\n1 - Adicionar Livro\n2 - Listar Livro\n--> "))

    if x == 1:
        add_livro()
    elif x == 2:
        listar_livros()
    else:
        print("Opção invalida")