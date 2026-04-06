from models.usuario import Usuario

class Professor(Usuario):
    def apresentar(self):
        print(f"Professor: {self.nome} - {self.get_email()}")