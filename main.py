from models.aluno import Aluno
from models.professor import Professor

usuarios = [
    Aluno("João", "joao@email.com"),
    Professor("Filipe", "filipe@email.com"),
    Aluno("Rebeca", "rebeca@email.com")
]

for u in usuarios:
    u.apresentar()