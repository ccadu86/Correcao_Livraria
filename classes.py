class Biblioteca:
    
    def __init__(self, nome):
        self.__nome = nome
        self.__acervo = {}
        self.__id = 0
    
    def addLivro(self, livro):
        self.__id += 1
        self.__acervo[self.__id] = livro
    
    def listar(self):
        return self.__acervo


class Livro:
    def __init__(self, nome):
        self.__nome = nome

    def getNome(self):
        return self.__nome