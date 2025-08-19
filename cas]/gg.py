import random
import os
import time

# Limpa a tela (Windows/Linux)
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Define o baralho
suits = ['♥', '♦', '♣', '♠']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
values = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, 
          '10': 10, 'J': 10, 'Q': 10, 'K': 10, 'A': 11}

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = values[rank]

    def __str__(self):
        return f"{self.rank}{self.suit}"

class Deck:
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in suits for rank in ranks]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()

class Hand:
    def __init__(self):
        self.cards = []
        self.value = 0
        self.aces = 0

    def add_card(self, card):
        self.cards.append(card)
        self.value += card.value
        if card.rank == 'A':
            self.aces += 1
        self.adjust_for_ace()

    def adjust_for_ace(self):
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1

    def __str__(self):
        return ', '.join([str(card) for card in self.cards])

class Player:
    def __init__(self, name, chips=100):
        self.name = name
        self.hand = Hand()
        self.chips = chips
        self.bet = 0

    def place_bet(self, amount):
        if amount > self.chips:
            raise ValueError(f"Não tem fichas suficientes. Você tem {self.chips}.")
        self.bet = amount
        self.chips -= amount

    def win_bet(self):
        self.chips += self.bet * 2
        self.bet = 0

    def push_bet(self):
        self.chips += self.bet
        self.bet = 0

class Banca:
    def __init__(self):
        self.hand = Hand()

# Função principal do jogo
def blackjack():
    clear()
    print("=== BEM-VINDO AO BLACKJACK ===")
    player_name = input("Digite seu nome: ")
    player = Player(player_name)
    banca = Banca()

    while True:
        deck = Deck()
        player.hand = Hand()
        banca.hand = Hand()

        # Apostar
        while True:
            try:
                bet = int(input(f"Você tem {player.chips} fichas. Quanto deseja apostar? "))
                player.place_bet(bet)
                break
            except ValueError as e:
                print(e)

        # Distribui cartas iniciais
        player.hand.add_card(deck.deal())
        player.hand.add_card(deck.deal())
        banca.hand.add_card(deck.deal())
        banca.hand.add_card(deck.deal())

        # Mostra mãos
        clear()
        print(f"Banca mostra: {banca.hand.cards[0]}")
        print(f"{player.name} mão: {player.hand} (valor: {player.hand.value})")

        # Turno do jogador
        while player.hand.value < 21:
            move = input("Deseja [H]it (comprar) ou [S]tand (parar)? ").lower()
            if move == 'h':
                player.hand.add_card(deck.deal())
                print(f"{player.name} mão: {player.hand} (valor: {player.hand.value})")
            elif move == 's':
                break
            else:
                print("Opção inválida. Use H ou S.")

        # Checa se o jogador estourou
        if player.hand.value > 21:
            print("Você estourou! Perdeu a aposta.")
        else:
            # Turno da banca
            print(f"\nBanca revela a mão: {banca.hand} (valor: {banca.hand.value})")
            while banca.hand.value < 17:
                time.sleep(1)
                banca.hand.add_card(deck.deal())
                print(f"Banca compra: {banca.hand.cards[-1]} (total: {banca.hand.value})")

            # Resultado
            if banca.hand.value > 21:
                print("Banca estourou! Você ganha!")
                player.win_bet()
            elif banca.hand.value > player.hand.value:
                print("Banca vence!")
            elif banca.hand.value < player.hand.value:
                print("Você vence!")
                player.win_bet()
            else:
                print("Empate!")
                player.push_bet()

        # Mostra fichas
        print(f"\nFichas atuais: {player.chips}")
        if player.chips == 0:
            print("Você ficou sem fichas. Fim de jogo!")
            break

        # Jogar novamente?
        again = input("Deseja jogar outra rodada? (S/N) ").lower()
        if again != 's':
            print("Obrigado por jogar!")
            break

if __name__ == "__main__":
    blackjack()
