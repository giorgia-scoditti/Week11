from dataclasses import dataclass
from model.author import Author

@dataclass
class Collaboration:
    a1 : Author # Object Relational Mapping (ORM).
    a2 : Author # Anziché memorizzare l'id dell'autore, memorizzo direttamente l'oggetto Author.
    p : int

    def __str__(self):
        return f'{self.a1} - {self.a2}: {self.p}'