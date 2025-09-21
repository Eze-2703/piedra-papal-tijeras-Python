nombre1 = input("¿Como se llama el Jugador 1?")
nombre2 = input("¿Como se llama el Jugador 2?")
    
jugador1 = input("Hola, ¿Que elijer? ¿Piedra, papel o tijeras?: ")
jugador2 = input("Hola, ¿Que elijer? ¿Piedra, papel o tijeras?: ")

condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijetas" and jugador2 == "papel"

if jugador1 == jugador2:
    print("Es un empate")
elif condicion1 or condicion2 or condicion3:
    print("Ganaste:" , nombre1)
else:
    print("gano:" , nombre2)