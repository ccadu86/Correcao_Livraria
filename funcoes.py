from classes import *

lib_jund = Biblioteca("Senai Jundiai")

def add_livro():
    lib_jund.addLivro(Livro("Volta ao mundo em 80 dias"))

def listar_livros():
    for chave, valor in lib_jund.listar().items():
        print(f'ID: {chave}\t Nome: {valor.getNome()}')