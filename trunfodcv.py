import random

# Função para criar as cartas do jogo
def criar_cartas():
    cartas = [
        {"Nome": "Fusca", "Velocidade": 120, "Potência": 70, "Peso": 800, "Ano": 1965},
        {"Nome": "Ferrari", "Velocidade": 300, "Potência": 500, "Peso": 1500, "Ano": 2020},
        {"Nome": "Caminhão", "Velocidade": 100, "Potência": 300, "Peso": 5000, "Ano": 2015},
        {"Nome": "Moto", "Velocidade": 250, "Potência": 150, "Peso": 200, "Ano": 2018},
        {"Nome": "Ônibus", "Velocidade": 90, "Potência": 200, "Peso": 8000, "Ano": 2010},
        {"Nome": "Carro Esportivo", "Velocidade": 280, "Potência": 400, "Peso": 1200, "Ano": 2019},
        {"Nome": "Carro Antigo", "Velocidade": 80, "Potência": 50, "Peso": 1000, "Ano": 1950},
        {"Nome": "Carrinho de Fórmula 1", "Velocidade": 350, "Potência": 800, "Peso": 700, "Ano": 2021}
    ]
    return cartas

# Função para exibir uma carta
def mostrar_carta(carta):
    print("=" * 30)
    for atributo, valor in carta.items():
        print(f"{atributo}: {valor}")
    print("=" * 30)

# Função principal do jogo
def super_trunfo():
    print("Bem-vindo ao Super Trunfo de Carros!")
    print("Você jogará contra o computador.")
    print("Você escolhe um atributo para comparar com a carta do computador.")
    print("O jogador com o maior valor no atributo escolhido vence a rodada!\n")
    
    # Criar e embaralhar as cartas
    cartas = criar_cartas()
    random.shuffle(cartas)
    
    # Distribuir as cartas
    metade = len(cartas) // 2
    jogador_cartas = cartas[:metade]
    computador_cartas = cartas[metade:]
    
    rodada = 1
    
    # Loop principal do jogo
    while jogador_cartas and computador_cartas:
        print(f"\n--- Rodada {rodada} ---")
        rodada += 1
        
        # Carta atual do jogador
        carta_jogador = jogador_cartas.pop(0)
        print("Sua carta:")
        mostrar_carta(carta_jogador)
        
        # Carta atual do computador
        carta_computador = computador_cartas.pop(0)
        print("Carta do computador:")
        mostrar_carta(carta_computador)
        
        # Jogador escolhe atributo
        print("Atributos disponíveis: Velocidade, Potência, Peso, Ano")
        atributo = input("Escolha um atributo para comparar: ").capitalize()
        
        # Validar a escolha do atributo
        while atributo not in ["Velocidade", "Potência", "Peso", "Ano"]:
            print("Atributo inválido! Escolha entre: Velocidade, Potência, Peso, Ano")
            atributo = input("Escolha um atributo para comparar: ").capitalize()
        
        # Comparar os valores
        valor_jogador = carta_jogador[atributo]
        valor_computador = carta_computador[atributo]
        
        print(f"\nSeu {atributo}: {valor_jogador}")
        print(f"{atributo} do computador: {valor_computador}")
        
        # Determinar o vencedor
        if valor_jogador > valor_computador:
            print("Você venceu esta rodada!")
            jogador_cartas.extend([carta_jogador, carta_computador])
        elif valor_computador > valor_jogador:
            print("O computador venceu esta rodada!")
            computador_cartas.extend([carta_computador, carta_jogador])
        else:
            print("Empate! As cartas voltam para os respectivos montes.")
            jogador_cartas.append(carta_jogador)
            computador_cartas.append(carta_computador)
        
        # Mostrar placar
        print(f"\nPlacar - Você: {len(jogador_cartas)} cartas | Computador: {len(computador_cartas)} cartas")
    
    # Fim do jogo
    if jogador_cartas:
        print("\nParabéns! Você venceu o jogo!")
    else:
        print("\nO computador venceu o jogo. Tente novamente!")

# Executar o jogo
if __name__ == "__main__":
    super_trunfo()