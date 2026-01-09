import random 
import time 

def iniciar_duelo(player1,player2):
    print(f"\n--- DUELO: {player1.nome} vs {player2.nome} ---")
    if len(player1.deck) < 30 or len(player2.deck) < 30:
        print("Erro! Ambos os jogadores precisam de 30 cartas no deck para lutar.")
        return
    
    pontos_player1 = 0
    pontos_player2 = 0
    deck1 = list(player1.deck)
    deck2 = list(player2.deck)
    random.shuffle(deck1)
    random.shuffle(deck2)


    for i in range(5):
        c1 = deck1[i]
        c2 = deck2[i]

        print(f"\nRonda {i+1}:")
        time.sleep(1)
        print(f"{player1.nome} jogou {c1.nome} (ATK {c1.ataque}) (DEF {c1.defesa})")
        time.sleep(0.5)
        print(f"{player2.nome} jogou {c2.nome} (ATK {c2.ataque}) (DEF {c2.defesa})")
        time.sleep(0.5)
        dano_ao_p2 = c1.ataque - c2.defesa

        if dano_ao_p2 > 0:
            print(f"Sucesso! {c1.nome} causou {dano_ao_p2} de dano a {player2.nome}.")
            pontos_player1 += 1
        else:
            print(f"{c2.nome} bloqueou o ataque de {c1.nome}")

        dano_ao_p1 = c2.ataque - c1.defesa
        if dano_ao_p1 > 0:
            print(f"Contra-ataque! {c2.nome} causou {dano_ao_p1} de dano a {player1.nome}")
            pontos_player2 += 1
        time.sleep(1.5)
    print("\n--- Resultado final ---")
    print(f"{player1.nome}: {pontos_player1} | {player2.nome}: {pontos_player2}")

    if pontos_player1 > pontos_player2:
        print(f"Vencedor: {player1.nome}")
        player1.vitorias += 1
        player1.moedas += 200
    elif pontos_player2 > pontos_player1:
        print(f"Vencedor: {player2.nome}")
        player2.vitorias += 1  
        player2.moedas += 200    