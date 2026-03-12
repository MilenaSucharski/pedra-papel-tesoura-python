import random

while True:
    print("== PEDRA PAPEL TESOURA ===")
    print("Escola uma opcao:")
    print("1 - PEDRA")
    print("2 - PAPEL")
    print("3 - TESOURA")

    jogador = int(input("Digite sua escolha: "))

    computador = random.randint(1,3)
    if computador == 1:
        print("Computador escolheu: PEDRA")
    elif computador == 2:
        print("Computador escolheu: PAPEL")
    else:
        print("Computador escolheu: TESOURA")
    print("Escolha do computador:", computador)

    if jogador == computador:
        print("Empate")
    elif jogador == 1 and computador == 3:
        print("Voce venceu!")
    elif jogador == 2 and computador == 1:
        print("Voce venceu!")
    elif jogador == 3 and computador == 2:
        print("Voce venceu!")
    else:
        print("Computador Venceu!")

    jogar_novamente = input("Quer continuar jogando? s/n: ")
    if jogar_novamente == "n":
        print("Obrigado por jogar!")
        break

        

