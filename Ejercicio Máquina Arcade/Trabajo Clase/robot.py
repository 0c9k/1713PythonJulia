import random


def jugar():
    # Retorna aleatòriament una jugada per al robot
    opcions = ["pedra", "paper", "tisora"]
    return random.choice(opcions)
