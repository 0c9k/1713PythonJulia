import random
import robot


def janken():
    print("\n--- PEDRA, PAPER, TISORA ---")
    print("Com vols jugar?")
    print("1. El primer que arribi a 3 victòries")
    print("2. Al millor de 5 rondes")

    mode = input("Tria una opció (1 o 2): ").strip()
    while mode not in ("1", "2"):
        print("Opció incorrecta. Tria 1 o 2.")
        mode = input("Tria una opció (1 o 2): ").strip()

    punts_usuari = 0
    punts_robot = 0
    ronda = 0

    while True:
        # Comprovem si ja s'ha acabat la partida segons el mode triat
        if mode == "1" and (punts_usuari == 3 or punts_robot == 3):
            break
        if mode == "2" and ronda == 5:
            break

        jugada_usuari = input("\nTria (pedra, paper, tisora): ").strip().lower()
        if jugada_usuari not in ("pedra", "paper", "tisora"):
            print("Jugada no vàlida. Escriu pedra, paper o tisora.")
            continue

        ronda += 1
        jugada_robot = robot.jugar()
        print(f"Ronda {ronda} -> Tu: {jugada_usuari} | Robot: {jugada_robot}")

        if jugada_usuari == jugada_robot:
            print("Empat!")
        elif (
            (jugada_usuari == "pedra" and jugada_robot == "tisora")
            or (jugada_usuari == "paper" and jugada_robot == "pedra")
            or (jugada_usuari == "tisora" and jugada_robot == "paper")
        ):
            print("Guanyes aquesta ronda!")
            punts_usuari += 1
        else:
            print("El robot guanya aquesta ronda!")
            punts_robot += 1

        print(f"Marcador -> Tu: {punts_usuari} | Robot: {punts_robot}")

    print("\n--- FINAL DE LA PARTIDA ---")
    if punts_usuari > punts_robot:
        print("Has guanyat la partida!")
    elif punts_robot > punts_usuari:
        print("El robot guanya la partida...")
    else:
        print("Empat final!")


def nana():
    print("\n--- ENDEVINAR EL NÚMERO ---")
    numero_secret = random.randint(1, 100)
    intents = 0

    while True:
        entrada = input("Introdueix un número entre 1 i 100: ").strip()

        try:
            numero_usuari = int(entrada)
        except ValueError:
            print("Error: has d'introduir un número enter.")
            continue

        intents += 1

        if numero_usuari > numero_secret:
            print("Massa alt")
        elif numero_usuari < numero_secret:
            print("Massa baix")
        else:
            print(f"Felicitats! Has endevinat el número en {intents} intents.")
            break
