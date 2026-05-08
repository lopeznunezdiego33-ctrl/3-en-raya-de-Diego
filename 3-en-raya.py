import random
import time

def imprimir_tablero(tablero):
    print("\n")
    for i, fila in enumerate(tablero):
        print(" " + " | ".join(fila))
        if i < 2:
            print("---+---+---")

def verificar_ganador(tablero, jugador):
    # Filas, columnas y diagonales
    lineas = []
    lineas.extend(tablero) # Filas
    lineas.extend([[tablero[j][i] for j in range(3)] for i in range(3)]) # Columnas
    lineas.append([tablero[i][i] for i in range(3)]) # Diagonal principal
    lineas.append([tablero[i][2-i] for i in range(3)]) # Diagonal inversa
    
    return [jugador, jugador, jugador] in lineas

def movimiento_ia(tablero):
    print("\nLa máquina está pensando...")
    time.sleep(1) # Simula pensamiento
    
    # 1. Intentar ganar o bloquear al jugador
    for simbolo in ["O", "X"]:
        for f in range(3):
            for c in range(3):
                if tablero[f][c] == " ":
                    tablero[f][c] = simbolo
                    if verificar_ganador(tablero, simbolo):
                        if simbolo == "O": return (f, c) # Gana la máquina
                        else: # Bloquea al humano
                            tablero[f][c] = "O"
                            return (f, c)
                    tablero[f][c] = " "

    # 2. Si no hay jugada crítica, elegir una vacía al azar
    espacios_vacios = [(f, c) for f in range(3) for c in range(3) if tablero[f][c] == " "]
    return random.choice(espacios_vacios)

def juego():
    tablero = [[" " for _ in range(3)] for _ in range(3)]
    turno_humano = True # El humano siempre empieza con X
    movimientos = 0

    while movimientos < 9:
        imprimir_tablero(tablero)
        
        if turno_humano:
            try:
                f = int(input("\nTu turno (X) - Fila (0-2): "))
                c = int(input("Tu turno (X) - Columna (0-2): "))
                if tablero[f][c] == " ":
                    tablero[f][c] = "X"
                    if verificar_ganador(tablero, "X"):
                        imprimir_tablero(tablero)
                        print("\n¡Has vencido a la máquina!")
                        return
                    turno_humano = False
                    movimientos += 1
                else:
                    print("Casilla ocupada.")
            except (ValueError, IndexError):
                print("Entrada inválida.")
        else:
            f, c = movimiento_ia(tablero)
            tablero[f][c] = "O"
            if verificar_ganador(tablero, "O"):
                imprimir_tablero(tablero)
                print("\nLa máquina ha ganado. ¡Más suerte la próxima!")
                return
            turno_humano = True
            movimientos += 1

    imprimir_tablero(tablero)
    print("\n¡Empate!")

if __name__ == "__main__":
    juego()