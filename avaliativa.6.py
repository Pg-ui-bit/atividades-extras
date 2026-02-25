class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def detalhes(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")

    def longo(self):
        return self.paginas > 300

livro1 = Livro("Diário de um banana","Jeffrey Patrick Kinney" , 481)
livro1.detalhes()
print("É um livro longo?", livro1.longo())