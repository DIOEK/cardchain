import hashlib
import time
import json
import os

class Transacao:
    def __init__(self,tipo,carta_id,remetente,destinatario,valor=0):
        self.id = hashlib.sha256(str(time.time()).encode()).hexdigest()[:8]
        self.tipo = tipo
        self.carta_id = carta_id
        self.remetente = remetente
        self.destinatario = destinatario
        self.valor = valor 
        self.timestamp = time.time()
    def transformar_em_dicionario(self):
        return vars(self)

class Bloco:
    def __init__(self,indice,transacoes,hash_anterior):
        self.indice = indice
        self.timestamp = time.time()
        self.transacoes = transacoes
        self.hash_anterior = hash_anterior
        self.nonce = 0
        self.hash = self.calcular_hash()
    def transformar_para_dicionario(self):
        dicionario = vars(self).copy() #transformamos a lista de objetos transacao em lista de dicionarios
        dicionario['transacoes'] = [transacao.transformar_em_dicionario() for transacao in self.transacoes]
        return dicionario
    
    def calcular_hash(self): #transf. os dados numa string p gerar o hash
        conteudo = str(self.indice) + str([vars(transacao) for transacao in self.transacoes]) + self.hash_anterior + str(self.nonce)
        return hashlib.sha256(conteudo.encode()).hexdigest()

    def minerar_bloco(self,dificuldade=2):
        alvo = "0" * dificuldade
        while self.hash[:dificuldade] != alvo:
            self.nonce += 1
            self.hash = self.calcular_hash()
        print(f"Bloco minerado! Hash: {self.hash}")

class Blockchain:
    def __init__(self):
        self.cadeia = [] #lista de blocos minerados
        self.pool_transacoes = [] #var temp. para transacoes
        self.dificuldade = 2 #00 no inicio da hash
        self.carregar_blockchain()
        self.criar_bloco_genesis()

    def criar_bloco_genesis(self):
        # o 1 bloco tem hash anterior 0
        bloco_genesis = Bloco(0,[],"0")
        self.cadeia.append(bloco_genesis)

    def adicionar_transacao(self,transacao):
        #adiciona a pool ate atingir 10
        self.pool_transacoes.append(transacao)
        print(f"Transação {transacao.id} adicionada à pool.")
        if len(self.pool_transacoes) >= 10:
            self.minerar_pool()

    def minerar_pool(self):
        #cria 1 bloco com as transacoes da pool
        ultimo_bloco = self.cadeia[-1]
        novo_bloco = Bloco(
            len(self.cadeia),
            self.pool_transacoes,
            ultimo_bloco.hash
        )
        #encontrar o nonce
        novo_bloco.minerar_bloco(self.dificuldade)
        self.cadeia.append(novo_bloco)
        self.pool_transacoes = [] #limpa a pool apos minerar
        self.guardar_blockchain()


    def validar_blockchain(self):
        for i in range(1,len(self.cadeia)):
            atual = self.cadeia[i]
            anterior = self.cadeia[i-1]

            if atual.hash != atual.calcular_hash():
                print(f"Erro! Conteúdo do bloco #{i} foi alterado!")
                return False
            
            if atual.hash_anterior != anterior.hash:
                print(f"Erro! Ligação quebrada entre Bloco #{i-1} e bloco #{i}")
                return False
        print("Blockchain validada com sucesso!")
        return True

    def guardar_blockchain(self):
        cadeia_dicionario = [bloco.transformar_para_dicionario() for bloco in self.cadeia]
        with open("blockchain.json","w",encoding="utf-8") as f:
            json.dump(cadeia_dicionario,f,indent=4)
            print("Blockchain guardada com sucesso!")

    def carregar_blockchain(self):
        if not os.path.exists("blockchain.json"):
            return
        with open("blockchain.json","r",encoding="utf-8") as f:
            dados = json.load(f)
            self.cadeia = []
            for bloco_dicionario in dados:#reconstruir transaçoes
                transacoes_recriadas = []
                for transacao in bloco_dicionario['transacoes']:
                    nova_transacao = Transacao(transacao['tipo'], transacao['carta_id'], transacao['remetente'], transacao['destinatario'], transacao['valor'])
                    nova_transacao.id = transacao['id']
                    nova_transacao.timestamp = transacao['timestamp']
                    transacoes_recriadas.append(nova_transacao)
#reconstruir bloco
                novo_bloco = Bloco(bloco_dicionario['indice'],transacoes_recriadas,bloco_dicionario['hash_anterior'])
                novo_bloco.timestamp = bloco_dicionario['timestamp']
                novo_bloco.nonce = bloco_dicionario['nonce']
                novo_bloco.hash = bloco_dicionario['hash']
                self.cadeia.append(novo_bloco)
                self.validar_blockchain() #validar integridade