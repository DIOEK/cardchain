import random
from carta import Carta

def gerar_carta():
    raridades = [
        ("COMUM", 60),
        ("RARA", 25),
        ("EPICA", 10),
        ("LENDARIA", 5)
    ]
# Requisito da Etapa 1: Categorias
    categorias = ["Ataque", "Defesa", "Magia", "Suporte"]
    escolha = random.randint(1, 100)
    acumulado = 0

    for raridade, prob in raridades:
        acumulado += prob
        if escolha <= acumulado:
            ataque = random.randint(1, 10)
            defesa = random.randint(1, 10)
            custo = random.randint(1, 8)
            nome = f"Carta {raridade}"
            # Escolhemos uma categoria aleatória
            categoria_escolhida = random.choice(categorias)
            return Carta(nome,categoria_escolhida, raridade, ataque, defesa, custo)
