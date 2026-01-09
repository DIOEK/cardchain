import uuid

class Jogador:
    def __init__(self, nome):
        self.id = str(uuid.uuid4())
        self.nome = nome
        self.moedas = 1000 #linha 46
        self.colecao = []

    def adicionar_carta(self, carta):
        self.colecao.append(carta)

    def mostrar_colecao(self):
        if not self.colecao:
            print("Coleção vazia.")
            return

        for carta in self.colecao:
            print(carta)
    
    def pode_pagar(self, valor):
        """Verifica se o jogador tem moedas suficientes."""
        return self.moedas >= valor

    def gastar_moedas(self, valor):
        """Subtrai o valor das moedas do jogador."""
        if self.pode_pagar(valor):
            self.moedas -= valor
            return True
        return False