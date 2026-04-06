class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self._email = email

    def get_email(self):
        return self._email

    def apresentar(self):
        print(f"Usuário: {self.nome} - {self.get_email()}")