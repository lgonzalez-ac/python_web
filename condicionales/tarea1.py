piedra = 1
papel = 2
tijera = 3

jugador1 = int(input("Jugador 1, elige piedra (1), papel (2) o tijera (3): "))
jugador2 = int(input("Jugador 2, elige piedra (1), papel (2) o tijera (3): "))
if jugador1 == jugador2:
    print("Empate")
elif (jugador1 == piedra and jugador2 == tijera) or (jugador1 == papel and jugador2 == piedra) or (jugador1 == tijera and jugador2 == papel):
    print("Jugador 1 gana")
else:
    print("Jugador 2 gana")
# fin del juego




