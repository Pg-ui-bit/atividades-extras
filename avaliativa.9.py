class Professor:
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina

    def lecionar(self):
        print(f"O professor {self.nome} ministra a disciplina de {self.disciplina}.")

professor1 = Professor("Carlos", "Matemática")
professor1.lecionar()