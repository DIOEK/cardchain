from gerador_cartas import gerar_carta
from blockchain import Blockchain,Transacao

def abrir_pacote(jogador,blockchain_global):
    custo = 100

    if jogador.gastar_moedas(custo):
        print(f"\nSucesso! Gastaste {custo} moedas.")
        print("\nA abrir pacote de 5 cartas...")

        for _ in range(5): #linha 149
            carta = gerar_carta()
            jogador.adicionar_carta(carta)
            print(carta)
            nova_transacao = Transacao(
                tipo="CRIACAO",
                carta_id=carta.id,
                remetente=None,
                destinatario=jogador.nome
            )
            blockchain_global.adicionar_transacao(nova_transacao)
    else:
        saldo_insuficiente = custo - jogador.moedas
        print(f"\nErro: Moedas insuficientes!")
        print(f"Tens: {jogador.moedas} moedas. Faltam {saldo_insuficiente} moedas para comprares este pacote.")        