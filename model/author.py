from dataclasses import dataclass

@dataclass
class Author:
   author_id : int
   name : str

   def __str__(self):
       return f"{self.name} ({self.author_id})"

   def __hash__(self):
       return hash(self.author_id)

   def __lt__(self, other):
       return self.author_id < other.author_id