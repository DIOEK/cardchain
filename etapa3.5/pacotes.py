from gerador_cartas import gerar_carta


def abrir_pacote(jogador):
    custo = 100

    if jogador.gastar_moedas(custo):
        print(f"\nSucesso! Gastaste {custo} moedas.")
        print("\nA abrir pacote de 5 cartas...")

        for _ in range(5): #linha 149
            carta = gerar_carta()
            jogador.adicionar_carta(carta)
            print(carta)

    else:
        saldo_insuficiente = custo - jogador.moedas
        print(f"\nErro: Moedas insuficientes!")
        print(f"Tens: {jogador.moedas} moedas. Faltam {saldo_insuficiente} moedas para comprares este pacote.")        