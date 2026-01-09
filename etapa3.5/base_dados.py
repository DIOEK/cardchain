import json
import os
from jogador import Jogador
from carta import Carta

def guardar_jogo(lista_jogadores):
    dados = []
    for jogador in lista_jogadores:
        info_jogador = {
            "nome": jogador.nome,
            "moedas": jogador.moedas,
            "vitorias" : jogador.vitorias,
            "colecao" : [vars(carta) for carta in jogador.colecao.values()],
            "decks_id" : [carta.id for carta in jogador.deck]
        }
        dados.append(info_jogador)

        with open("savegame.json","w",encoding="utf-8") as f:
            json.dump(dados,f,indent=4)

def carregar_jogo():
    if not os.path.exists("savegame.json"):
        return []
    with open("savegame.json", "r") as file:
        dados_brutos = json.load(file)
    
    lista_recriada = []
    for dados in dados_brutos:
        print(f"A tentar carregar o jogador: {dados['nome']}")
        novo_jogador = Jogador(dados["nome"])
        novo_jogador.moedas = dados.get("moedas",0)
        novo_jogador.vitorias = dados.get("vitorias",0)
        novo_jogador.derrotas = dados.get("derrotas",0)

        
        for carta_info in dados.get("colecao", []):
            try:
                nova_carta = Carta(
                    carta_info["nome"],
                    carta_info["categoria"],
                    carta_info["raridade"],
                    carta_info["ataque"],
                    carta_info["defesa"],
                    carta_info["custo"],
                )
                nova_carta.id = carta_info["id"]
                novo_jogador.colecao[nova_carta.id] = nova_carta
            except Exception as e:
                print(f"Erro ao carregar uma carta de {novo_jogador.nome}: {e}")
        
        
        for carta_id in dados.get("decks_id", []):
            if carta_id in novo_jogador.colecao:
                novo_jogador.deck.append(novo_jogador.colecao[carta_id])
        
        
        lista_recriada.append(novo_jogador)
        print(f"Jogador {novo_jogador.nome} carregado com sucesso!")

    return lista_recriada 
    
def mostrar_ranking(lista_jogadores):
    if not lista_jogadores:
        print("Ainda não existem jogadores registados.")
        return
    
    ranking = sorted(lista_jogadores, key=lambda jogador: jogador.vitorias, reverse=True)
    print("- CLASSIFICAÇÃO DOS JOGADORES ---")

    for i, jogador in enumerate(ranking,start=1):
        print(f"{i}. {jogador.nome} - {jogador.vitorias} vitórias - {jogador.derrotas} derrotas")

    print("------------------------------\n")    