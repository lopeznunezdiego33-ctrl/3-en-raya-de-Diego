import random
import time
import os

# Colores ANSI
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[36m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"

def limpiar_pantalla():
    # Limpia la consola según el sistema operativo
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_tablero(tablero):
    limpiar_pantalla()
    print(f"\n{BOLD}{YELLOW}      TRES EN RAYA{RESET}")
    print(f"{CYAN}    0     1     2  {RESET}") # Índices de columnas
    
    linea_horizontal = f"  {BOLD}═══╬═════╬═════╬═════{RESET}"
    
    for i, fila in enumerate(tablero):
        # Dar color a las fichas
        f_coloreada = []
        for casilla in fila:
            if casilla == "X": f_coloreada.append(f"{RED}{BOLD}X{RESET}")
            elif casilla == "O": f_coloreada.append(f"{GREEN}{BOLD}O{RESET}")
            else: f_coloreada.append(" ")
            
        print(f"{CYAN}{i}{RESET}  ║  {f_coloreada[0]}  ║  {f_coloreada[1]}  ║  {f_coloreada[2]}  ║")
        if i < 2:
            print(f"  ╠═════╬═════╬═════╣")
    print(f"  ╚═════╩═════╩═════╝\n")

def verificar_ganador(tablero, jugador):
    # Lógica de filas, columnas y diagonales
    for i in range(3):
        if all([tablero[i][j] == jugador for j in range(3)]) or \
           all([tablero[j][i] == jugador for j in range(3)]):
            return True
    if tablero[0][0] == tablero[1][1] == tablero[2][2] == jugador or \
       tablero[0][2] == tablero[1][1] == tablero[2][0] == jugador:
        return True
    return False

def movimiento_ia(tablero):
    print(f"{YELLOW}🤖 La máquina está analizando la jugada...{RESET}")
    time.sleep(1.2)
    # Estrategia básica: ganar, bloquear o azar
    for s in ["O", "X"]:
        for f in range(3):
            for c in range(3):
                if tablero[f][c] == " ":
                    tablero[f][c] = s
                    if verificar_ganador(tablero, s):
                        tablero[f][c] = "O"
                        return (f, c)
                    tablero[f][c] = " "
    
    libres = [(f, c) for f in range(3) for c in range(3) if tablero[f][c] == " "]
    return random.choice(libres)

def juego():
    tablero = [[" " for _ in range(3)] for _ in range(3)]
    turno_humano = True
    movimientos = 0

    while movimientos < 9:
        imprimir_tablero(tablero)
        
        if turno_humano:
            print(f"{BOLD}Tu turno ({RED}X{RESET})")
            try:
                f = int(input(f"Fila (0-2): "))
                c = int(input(f"Columna (0-2): "))
                if tablero[f][c] == " ":
                    tablero[f][c] = "X"
                    if verificar_ganador(tablero, "X"):
                        imprimir_tablero(tablero)
                        print(f"{GREEN}{BOLD}¡VICTORIA HUMANA! 🎉{RESET}\n")
                        return
                    turno_humano = False
                    movimientos += 1
                else:
                    print(f"{RED}Casilla ocupada.{RESET}")
                    time.sleep(1)
            except (ValueError, IndexError):
                print(f"{RED}Entrada no válida.{RESET}")
                time.sleep(1)
        else:
            f, c = movimiento_ia(tablero)
            tablero[f][c] = "O"
            if verificar_ganador(tablero, "O"):
                imprimir_tablero(tablero)
                print(f"{RED}{BOLD}LA MÁQUINA GANA. 🤖{RESET}\n")
                return
            turno_humano = True
            movimientos += 1

    imprimir_tablero(tablero)
    print(f"{YELLOW}{BOLD}¡EMPATE TÉCNICO!{RESET}\n")

if __name__ == "__main__":
    juego()