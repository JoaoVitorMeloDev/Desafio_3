from models.usuario import Usuario

class Aluno(Usuario):
    def apresentar(self):
        print(f"Aluno: {self.nome} - {self.get_email()}")