from .rarity import Rarity

class Carta:
    def __init__(self,name, cid, rarity: Rarity):
        self._name = name
        self._id = cid
        self._rarity = rarity
    
    @property
    def name(self):
        return self._name
    
    @property
    def cid(self):
        return self._id
    
    @property
    def rarity(self):
        return self._rarity
    
    def __str__(self):
        return ( 
            f"Card name: {self.name}\n"
            f"Card id: {self.cid}\n"
            f"Card rarity: {self.rarity}"
        )