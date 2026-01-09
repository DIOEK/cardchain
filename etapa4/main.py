from jogador import Jogador
from gerador_cartas import gerar_carta,teste_preencher_deck
from pacotes import abrir_pacote
from combate import iniciar_duelo
from base_dados import guardar_jogo,mostrar_ranking,carregar_jogo
from blockchain import Blockchain, Transacao
blockchain_global = Blockchain()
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
            abrir_pacote(jogador,blockchain_global)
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
def menu_blockchain(blockchain_global):
    while True:
        print("\n=== MENU BLOCKCHAIN ===")
        print("1. Ver Cadeia Completa")
        print("2. Ver Pool de Transacoes")
        print("3. Minerar Bloco Manualmente") 
        print("4. Validar Blockchain")
        print("5. Simular Fraude")
        print("6. Voltar")
        escolha = input("\nEscolha: ")

        if escolha == "1":
            print(f"\nTotal de blocos: {len(blockchain_global.cadeia)}")
            for bloco in blockchain_global.cadeia:
                print(f"\nBloco #{bloco.indice}")
                print(f"Timestamp: {bloco.timestamp}")
                print(f"Hash Anterior: {bloco.hash_anterior}")
                print(f"Hash: {bloco.hash}")
                print(f"Transacoes: {len(bloco.transacoes)}")
                print(f"Nonce: {bloco.nonce}") 

        elif escolha == "2":
            print(f"\n Transações pendentes (Pool): {len(blockchain_global.pool_transacoes)}")
            for transacao in blockchain_global.pool_transacoes:
                print(f"- [{transacao.tipo}] Carta ID: {transacao.carta_id} | Destinatário: {transacao.destinatario}")

        elif escolha == "3":
            if len(blockchain_global.pool_transacoes) > 0:
                blockchain_global.minerar_pool()
            else:
                print("Pool vazia, não há nada para minerar.")
        elif escolha == "4":
            blockchain_global.validar_blockchain()
        
        elif escolha == "5":
            if len(blockchain_global.cadeia) > 1:
                blockchain_global.cadeia[1].transacoes[0].destinatario = "Fraude"
                print("Fraude simulada no Bloco #1.")
            else:
                print("Cria pelo menos um bloco (10 cartas) para simular fraude")
        elif escolha == "6":
            break

def main_menu(): #meu principal do jogo
    lista_de_jogadores = carregar_jogo()
    print(f"Bem-vindo! Foram carregados {len(lista_de_jogadores)} jogadores.")

    while True:
        print("\n=== CardChain - Menu Principal ===")
        print("1. Criar Novo Jogador")
        print("2. Seleccionar Jogador Existente")
        print("3. Listar Jogadores")
        print("4. Combate entre 2 jogadores")
        print("5. Ver Ranking de Classificação")
        print("6. MENU BLOCKCHAIN")
        print("7. Guardar e Sair")
        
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
            if len(lista_de_jogadores) < 2:
                print("Erro. Precisas de pelo menos 2 jogadores criados para lutar!")
                continue
            print("\nEscolha o primeiro lutador:")
            for i,jogador in enumerate(lista_de_jogadores):
                print(f"{i+1}. {jogador.nome}")
            indice1 = int(input("Número: ")) - 1
            print("\nEscolha o segundo lutador:")
            for i,j in enumerate(lista_de_jogadores):
                if i != indice1:
                    print(f"{i+1}. {jogador.nome}")
            indice2 = int(input("Número: ")) - 1
            iniciar_duelo(lista_de_jogadores[indice1],lista_de_jogadores[indice2])            
        elif opcao == "5":
            mostrar_ranking(lista_de_jogadores)
        elif opcao == "6":
            menu_blockchain(blockchain_global)
        elif opcao == "7":
            guardar_jogo(lista_de_jogadores)
            blockchain_global.guardar_blockchain()
            print("Dados guardados! Até à próxima!")
            break
        elif opcao == "99": # Opção secreta para testes
             if not lista_de_jogadores:
                 print("Cria um jogador primeiro!")
             else:
                 # Dá 30 cartas ao último jogador criado
                 teste_preencher_deck(lista_de_jogadores[-1])
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main_menu()  