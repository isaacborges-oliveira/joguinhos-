import random
import time
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

symbols = ['🎃', '👻', '🧙‍♀️', '💀', '🦇', '🧟', '🧛', '🕷️']

def draw_machine(reels, balance, bet, message, rodadas):
    clear()
    print("        ╭────────────────────────────────────────────────────────────╮")
    print("        │                     🎃 HALLOWEEN 🎃                        │")
    print("╭───────┴────────────────────────────────────────────────────────────┴───────╮")
    print(f"│ Saldo: {balance:<6}  │  Aposta: {bet:<4}  │  Rodadas: {rodadas:<4}                           │")
    print("├────────────────────────────────────────────────────────────────────────────┤")
    print("│                                                                            │")
    for i in range(3):
        print("│     ", end="")
        for reel in reels:
            print(f"[ {reel[i]} ] ", end=" ")
        print(" " * 15 + "│")
    print("│                                                                            │")
    print("├────────────────────────────────────────────────────────────────────────────┤")
    print("│ [S] Girar   [+/-] Alterar Aposta   [Q] Sair                                │")
    print("├────────────────────────────────────────────────────────────────────────────┤")
    print(f"│ Mensagem: {message:<60}     │")
    print("╰────────────────────────────────────────────────────────────────────────────╯")

def bonus_caldeiroes(balance):
    clear()
    print("🎃 HALLOWEEN - FASE BÔNUS 🎃")
    print("\nMULTIPLIQUE SEU BÔNUS!")
    print("\nEscolha um caldeirão (1-5):\n")

    caldeiroes = ["🪣"] * 5
    valores = [50, 75, 100, 150, "BÔNUS"]
    random.shuffle(valores)

    print(" ".join([f"[{i+1}]" for i in range(5)]))
    print(" ".join(caldeiroes))
    escolha = None
    while escolha not in ["1", "2", "3", "4", "5"]:
        escolha = input("\nDigite o número do caldeirão: ")

    premio = valores[int(escolha)-1]
    if premio == "BÔNUS":
        ganho = balance // 10
        print(f"\n🎉 VOCÊ GANHOU UM BÔNUS ESPECIAL: +{ganho} fichas!")
        balance += ganho
    else:
        print(f"\n🎉 VOCÊ GANHOU {premio} fichas!")
        balance += premio

    input("\nPressione ENTER para voltar ao jogo...")
    return balance

def bonus_roleta(balance):
    clear()
    print("🎃 HALLOWEEN - ROLETA DA SORTE 🎃\n")
    setores = list(range(1, 25))
    premio_final = random.choice(setores)
    multiplicadores = {
        range(1, 5): 10,
        range(5, 9): 20,
        range(9, 13): 30,
        range(13, 17): 50,
        range(17, 21): 75,
        range(21, 25): 100
    }

    for _ in range(random.randint(15, 25)):
        setor_atual = random.choice(setores)
        print(f"🌀 Rodando... Setor {setor_atual}")
        time.sleep(0.05)
        clear()
        print("🎃 HALLOWEEN - ROLETA DA SORTE 🎃\n")

    print(f"🎯 Caiu no setor {premio_final}!")
    ganho = 0
    for faixa, mult in multiplicadores.items():
        if premio_final in faixa:
            ganho = balance // 10 * mult // 10
            break

    print(f"💰 Você ganhou {ganho} fichas!")
    balance += ganho
    input("\nPressione ENTER para voltar ao jogo...")
    return balance

def spin_reels():
    # 5% de chance de vitória completa (linha inteira)
    r = random.random()
    if r < 0.01:
        simbolo = random.choice(symbols)
        return [[simbolo for _ in range(3)] for _ in range(5)]
    else:
        return [[random.choice(symbols) for _ in range(3)] for _ in range(5)]

def check_win(reels):
    for i in range(3):
        linha = [reel[i] for reel in reels]
        # Vitória parcial: pelo menos 3 iguais
        for s in symbols:
            if linha.count(s) >= 3:
                return True
    return False

def slot_machine():
    balance = 500
    bet = 50
    message = "Bem-vindo ao cassino do Halloween!"
    reels = spin_reels()
    rodadas = 0

    while True:
        draw_machine(reels, balance, bet, message, rodadas)
        key = input("Escolha: ").lower()

        if key == 'q':
            break
        elif key == 's':
            if bet > balance:
                message = "Saldo insuficiente!"
                continue

            balance -= bet
            rodadas += 1

            for _ in range(10):
                reels = spin_reels()
                draw_machine(reels, balance, bet, "Girando...", rodadas)
                time.sleep(0.1)

            if check_win(reels):
                # Se 5 iguais
                linha = reels[0]  # só pra verificar
                if all(sym == linha[0] for sym in linha):
                    win_amount = bet * 20
                else:
                    win_amount = bet * 3
                balance += win_amount
                message = f"Ganhou {win_amount} fichas! 🎉"
            else:
                message = "Perdeu 😢"

            if rodadas % 14 == 0:
                message = "Fase bônus desbloqueada! 🎁"
                draw_machine(reels, balance, bet, message, rodadas)
                time.sleep(1)
                balance = bonus_caldeiroes(balance)
                if random.random() <= 0.2:
                    message = "Roleta da sorte! 🎯"
                    draw_machine(reels, balance, bet, message, rodadas)
                    time.sleep(1)
                    balance = bonus_roleta(balance)

        elif key == '+':
            if bet < balance:
                bet += 10
        elif key == '-':
            if bet > 10:
                bet -= 10

if __name__ == "__main__":
    slot_machine()
