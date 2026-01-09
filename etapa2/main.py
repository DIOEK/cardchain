from jogador import Jogador
from gerador_cartas import gerar_carta
from pacotes import abrir_pacote

def menu_do_jogador(jogador):
    while True:
        print(f"\n=== CardChain: {jogador.nome} ===")
        print(f"Moedas: {jogador.moedas} | Cartas: {len(jogador.colecao)}")
        print("1. Abrir Pacote de 5 Cartas (100 moedas)")
        print("2. Ver Coleção de Cartas")
        print("3. Ver Deck de Batalha")
        print("4. Adicionar/Remover Carta do Deck")
        print("5. Filtrar Coleção por Raridade")
        print("6. Voltar ao Menu Principal")

        escolha = input("Escolha: ")

        if escolha == "1":
            #aqui chamamos a função que foi criada em pacotes.py linha 149
            abrir_pacote(jogador)
        elif escolha == "2":
            #mostra as cartas que o jogador tem linha 150
            jogador.mostrar_colecao()
        elif escolha == "3":
            print(f"\n--- Deck de Batalha ({len(jogador.deck)}/30) ---")
            if not jogador.deck:
                print("O Deck está vazio!")
            for carta in jogador.deck:
                print(carta)                                                                                      
        elif escolha == "4":
            jogador.mostrar_colecao()
            id_escolhido = input("\nDigite o ID completo da carta para adicionar/remover: ")
            jogador.gerir_deck(id_escolhido)
        
        elif escolha == "5":
            r = input("Qual raridade (COMUM, RARA, ÉPICA, LENDÁRIA)?").upper()
            filtradas = [c for c in jogador.colecao.values() if c.raridade == r]
            print(f"\n--- Cartas {r} ---")
            for c in filtradas:
                print(c)
            if not filtradas:
                print("Nenhuma carta encontrada com essa raridade.")
        elif escolha == "6":
                    break
        else:
            print("Opção inválida!")

def main_menu(): #meu principal do jogo
    lista_de_jogadores = [] #onde guardamos os objetos jogador

    while True:
        print("\n=== CardChain - Menu Principal ===")
        print("1. Criar Novo Jogador")
        print("2. Seleccionar Jogador Existente")
        print("3. Listar Jogadores")
        print("4. Sair")
        
        opcao = input("Escolha: ") #linha 141

        if opcao == "1":
            nome = input("Nome do novo jogador: ")
            novo_j = Jogador(nome) #linha 137
            lista_de_jogadores.append(novo_j)
            print(f"Jogador {nome} criado com sucesso!")

        elif opcao == "2":
            if not lista_de_jogadores:
                print("Não há jogadores. Sê o primeiro!")
                continue

            print("\nJogadores disponíveis:")
            for i,jog in enumerate(lista_de_jogadores):
            #usamos o i+1 para o utilizador escolher 1,2,3..
                print(f"{i+1}. {jog.nome} ({jog.moedas} moedas, {len(jog.colecao)} cartas)") # linhas 142,143

            try:
                indice = int(input("Escolher jogador pelo número: ")) - 1
                menu_do_jogador(lista_de_jogadores[indice]) #linha 146
            except (ValueError,IndexError):
                print("número de jogador inválido!")
        elif opcao == "3":
        #requisitos da etapa 1 : listar jogadores linha 139
            if not lista_de_jogadores:
                print("Lista Vazia.")
            else:
                for jog in lista_de_jogadores:
                    print(f"- {jog.nome} | Moedas: {jog.moedas} | Cartas: {len(jog.colecao)}")
        elif opcao == "4":
            print("Bye bye!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main_menu()  