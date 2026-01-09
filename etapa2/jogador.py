import uuid

class Jogador:
    def __init__(self, nome):
        self.id = str(uuid.uuid4())
        self.nome = nome
        self.moedas = 1000 #linha 46
        self.colecao = {}
        self.deck = []
        self.vitorias = 0
        self.derrotas = 0

    def adicionar_carta(self, carta):
        self.colecao[carta.id] = carta

    def mostrar_colecao(self):
        if not self.colecao:
            print("Coleção vazia.")
            return
        print(f"\n--- Coleção de {self.nome} ---")
        for carta in self.colecao.values():
            print(f"ID: {carta.id} | {carta}")
    
    def remover_carta(self, carta_id):
        # remocao sem precisar de percorrer a lista toda
        if carta_id in self.colecao:
            del self.colecao[carta_id]

    def pode_pagar(self, valor):
        """verifica se o jogador tem moedas suficientes"""
        return self.moedas >= valor

    def gastar_moedas(self, valor):
        """subtrai o valor das moedas do jogador"""
        if self.pode_pagar(valor):
            self.moedas -= valor
            return True
        return False
    

    def gerir_deck(self, carta_id):
        """Adiciona ou remove uma carta do deck de batalha."""
        if carta_id not in self.colecao:
            print("Erro: Esta carta não te pertence!")
            return

        carta = self.colecao[carta_id]

        if carta in self.deck:
            self.deck.remove(carta)
            print(f"Carta {carta.nome} removida do deck.")
        else:
            if len(self.deck) >= 30:
                print("Erro: Deck cheio (máximo 30 cartas)!")
            else:
                self.deck.append(carta)
                print(f"Carta {carta.nome} adicionada ao deck.")