class Jogador:
    #ok primeiro de tudo vamos definir a interface do jogador
    def __init__(self, uid, name, coins, cards=None):
        self._id = uid
        self._name = name
        self._coins = coins
        self._cards = cards if cards is not None else []

    #GETTERS
    @property
    def uid(self):
        return self._id
    
    @property
    def name(self):
        return self._name
    
    @property
    def coins(self):
        return self._coins
    
    @property
    def cards(self):
        return self._cards
    
    def add_cards(self, card):
        self.cards.append(card)
    
    def remove_cards(self, card):
        self.cards.pop(card)
    
    def add_coins(self, adding_coin):
        self.coins += adding_coin
    
    def remove_coins(self, removing_coin):
        self.coins -= removing_coin

    def __str__(self):
        return (
            f"User id: {self.uid}\n"
            f"User name: {self.name}\n"
            f"Coins: {self.coins}\n"
            f"Card List: {self.cards}"
        )
