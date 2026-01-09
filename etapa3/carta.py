import uuid

class Carta:
    def __init__(self, nome, categoria, raridade, ataque, defesa, custo):
        self.id = str(uuid.uuid4())
        self.nome = nome
        self.categoria = categoria
        self.raridade = raridade
        self.ataque = ataque
        self.defesa = defesa
        self.custo = custo

    def __str__(self):
        return f"[{self.raridade}] {self.nome} ({self.categoria}) | ATK:{self.ataque} DEF:{self.defesa} CUSTO:{self.custo}"
