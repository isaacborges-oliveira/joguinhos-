import random
import os
import time

# Limpa a tela
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Definições do baralho
suits_symbols = {'♥':'♥','♦':'♦','♣':'♣','♠':'♠'}
suits = list(suits_symbols.keys())
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

# Cria carta ASCII
def draw_card(card):
    rank = card['rank']
    suit = card['suit']
    if len(rank) == 1:
        rank = rank + " "
    return [
        "┌─────┐",
        f"│{rank}   │",
        f"│  {suit}  │",
        f"│   {rank}│",
        "└─────┘"
    ]

# Mostra várias cartas lado a lado
def show_cards(cards):
    lines = [""]*5
    for card in cards:
        card_lines = draw_card(card)
        for i in range(5):
            lines[i] += card_lines[i] + " "
    for line in lines:
        print(line)

# Classes básicas
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.chips = 100
        self.active = True
        self.bet = 0

    def place_bet(self, amount):
        amount = min(amount, self.chips)
        self.chips -= amount
        self.bet += amount

class Deck:
    def __init__(self):
        self.cards = [{'rank':r,'suit':s} for r in ranks for s in suits]
        random.shuffle(self.cards)
    
    def deal(self):
        return self.cards.pop()

# Função principal
def poker_game():
    clear()
    print("=== TEXAS HOLD'EM POKER ===")
    num_players = int(input("Número de jogadores (2-4): "))
    players = [Player(input(f"Nome do jogador {i+1}: ")) for i in range(num_players)]
    deck = Deck()

    # Distribui cartas
    for player in players:
        player.hand = [deck.deal(), deck.deal()]

    # Mostra cartas dos jogadores
    clear()
    print("=== CARTAS DOS JOGADORES ===")
    for player in players:
        print(f"{player.name} ({player.chips} fichas):")
        show_cards(player.hand)
        print()

    # Rodada de apostas simplificada
    pot = 0
    for player in players:
        if player.active:
            bet = int(input(f"{player.name}, quanto deseja apostar? (0 para passar): "))
            if bet == 0:
                player.active = False
            else:
                player.place_bet(bet)
                pot += bet

    # Cartas comunitárias
    community = []
    stages = ["FLOP", "TURN", "RIVER"]
    num_cards = [3,1,1]

    for stage, n in zip(stages,num_cards):
        community += [deck.deal() for _ in range(n)]
        clear()
        print(f"=== {stage} ===")
        show_cards(community)
        print(f"\nPot: {pot} fichas")
        time.sleep(1)

    # Mostrar mãos finais
    clear()
    print("=== MÃOS FINAIS ===")
    for player in players:
        print(f"{player.name}:")
        show_cards(player.hand + community)
        print()

    print(f"\nPot total: {pot} fichas")
    print("Fim da rodada! (Avaliação de mãos não implementada neste exemplo)")

if __name__ == "__main__":
    poker_game()
