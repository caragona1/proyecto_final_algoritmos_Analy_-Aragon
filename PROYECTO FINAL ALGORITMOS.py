# -*- coding: utf-8 -*-
from typing import List, Tuple

# -----------------------------
# Utilidades de tablero
# -----------------------------
def inicializar_tablero() -> List[List[str]]:
    """Crea un tablero 3x3 con espacios en blanco."""
    return [[' ' for _ in range(3)] for _ in range(3)]


def mostrar_tablero(tablero: List[List[str]]) -> None:
    """Imprime el tablero en formato amigable.

    Las posiciones de movimiento son del 1 al 9:
      1 | 2 | 3
      4 | 5 | 6
      7 | 8 | 9
    """
    print("\n    1   2   3")
    print("  ┌───┬───┬───┐")
    for i, fila in enumerate(tablero, start=1):
        print(f"{i} │ {fila[0]} │ {fila[1]} │ {fila[2]} │")
        if i < 3:
            print("  ├───┼───┼───┤")
    print("  └───┴───┴───┘\n")


def posicion_a_indices(pos: int) -> Tuple[int, int]:
    """Convierte posición 1-9 a índices de la matriz (fila, columna)."""
    pos -= 1
    return pos // 3, pos % 3


def casilla_libre(tablero: List[List[str]], pos: int) -> bool:
    """Devuelve True si la casilla (1-9) está vacía."""
    f, c = posicion_a_indices(pos)
    return tablero[f][c] == ' '


def colocar_jugada(tablero: List[List[str]], pos: int, ficha: str) -> None:
    """Coloca 'X' u 'O' en la casilla indicada (1-9)."""
    f, c = posicion_a_indices(pos)
    tablero[f][c] = ficha


# -----------------------------
# Reglas del juego
# -----------------------------
def verificar_ganador(tablero: List[List[str]], ficha: str) -> bool:
    """True si 'ficha' ganó."""
    lineas = []

    # Filas y columnas
    for i in range(3):
        lineas.append([tablero[i][0], tablero[i][1], tablero[i][2]])  # fila i
        lineas.append([tablero[0][i], tablero[1][i], tablero[2][i]])  # columna i

    # Diagonales
    lineas.append([tablero[0][0], tablero[1][1], tablero[2][2]])
    lineas.append([tablero[0][2], tablero[1][1], tablero[2][0]])

    # ¿Alguna línea contiene la misma ficha?
    for linea in lineas:
        if all(celda == ficha for celda in linea):
            return True
    return False


def tablero_lleno(tablero: List[List[str]]) -> bool:
    """True si todas las casillas están ocupadas."""
    for fila in tablero:
        for celda in fila:
            if celda == ' ':
                return False
    return True


def cambiar_turno(ficha: str) -> str:
    """Alterna entre 'X' y 'O'."""
    return 'O' if ficha == 'X' else 'X'


# -----------------------------
# Interacción con el usuario
# -----------------------------
def pedir_movimiento(jugador: str, tablero: List[List[str]]) -> int:
    """Solicita y valida un movimiento (1-9)."""
    while True:
        entrada = input(f"Jugador {jugador}, elige una posición (1-9): ").strip()
        # Validación de tipo
        if not entrada.isdigit():
            print("✗ Debes ingresar un número del 1 al 9.")
            continue
        pos = int(entrada)
        # Validación de rango
        if pos < 1 or pos > 9:
            print("✗ Posición fuera de rango. Usa números del 1 al 9.")
            continue
        # Validación de disponibilidad
        if not casilla_libre(tablero, pos):
            print("✗ Esa casilla ya está ocupada. Elige otra.")
            continue
        return pos


def mostrar_reglas() -> None:
    """Muestra reglas básicas de Totito."""
    print("""\nREGLAS BÁSICAS
- Dos jugadores: 'X' y 'O'.
- Turnos alternados. Gana quien forme 3 en línea (fila, columna o diagonal).
- Las posiciones del 1 al 9 se asignan así:
  1 | 2 | 3
  4 | 5 | 6
  7 | 8 | 9
- Si se llenan todas las casillas sin 3 en línea, es EMPATE.\n""")


# -----------------------------
# Lógica de una partida
# -----------------------------
def jugar_partida() -> None:
    tablero = inicializar_tablero()
    turno = 'X'
    print("\n¡Comienza la partida! 'X' empieza.\n")
    mostrar_tablero(tablero)

    while True:
        pos = pedir_movimiento(turno, tablero)
        colocar_jugada(tablero, pos, turno)
        mostrar_tablero(tablero)

        if verificar_ganador(tablero, turno):
            print(f"🎉 ¡Jugador {turno} ha ganado!\n")
            break
        if tablero_lleno(tablero):
            print("🤝 ¡Empate! No hay más movimientos posibles.\n")
            break
        turno = cambiar_turno(turno)

    # Opción de volver a jugar
    while True:
        again = input("¿Deseas jugar otra vez? (s/n): ").strip().lower()
        if again in ('s', 'si', 'sí'):
            jugar_partida()
            return
        elif again in ('n', 'no'):
            print("Volviendo al menú principal...\n")
            return
        else:
            print("Responde con 's' o 'n'.")


# -----------------------------
# Menú principal
# -----------------------------
def menu_principal() -> None:
    while True:
        print("""============================
        TOTITO (Tic-Tac-Toe)
============================
1) Iniciar partida
2) Mostrar reglas
3) Salir
""")
        opcion = input("Elige una opción (1-3): ").strip()
        if opcion == '1':
            jugar_partida()
        elif opcion == '2':
            mostrar_reglas()
        elif opcion == '3':
            print("¡Gracias por jugar! 👋\n")
            break
        else:
            print("Opción inválida. Intenta de nuevo.\n")


# Punto de entrada
if __name__ == '__main__':
    menu_principal()