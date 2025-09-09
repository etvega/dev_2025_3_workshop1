import random

class Games:
    def piedra_papel_tijera(self, jugador1, jugador2):
        opciones = ["piedra", "papel", "tijera"]
        j1 = jugador1.lower()
        j2 = jugador2.lower()

        if j1 not in opciones or j2 not in opciones:
            return "invalid"

        if j1 == j2:
            return "empate"
        if (j1 == "piedra" and j2 == "tijera") or \
           (j1 == "papel" and j2 == "piedra") or \
           (j1 == "tijera" and j2 == "papel"):
            return "jugador1"
        return "jugador2"

    def adivinar_numero_pista(self, secreto, intento):
        if intento == secreto:
            return "correcto"
        elif intento > secreto:
            return "muy alto"
        else:
            return "muy bajo"

    def ta_te_ti_ganador(self, tablero):
        # Filas y columnas
        for i in range(3):
            if tablero[i][0] != " " and tablero[i][0] == tablero[i][1] == tablero[i][2]:
                return tablero[i][0]
            if tablero[0][i] != " " and tablero[0][i] == tablero[1][i] == tablero[2][i]:
                return tablero[0][i]

        # Diagonales
        if tablero[0][0] != " " and tablero[0][0] == tablero[1][1] == tablero[2][2]:
            return tablero[0][0]
        if tablero[0][2] != " " and tablero[0][2] == tablero[1][1] == tablero[2][0]:
            return tablero[0][2]

        # Empate o continua
        for fila in tablero:
            if " " in fila:
                return "continua"
        return "empate"

    def generar_combinacion_mastermind(self, longitud, colores):
        return [random.choice(colores) for _ in range(longitud)]

    def validar_movimiento_torre_ajedrez(self, x1, y1, x2, y2, tablero):
        # Fuera de rango
        if not (0 <= x1 < 8 and 0 <= y1 < 8 and 0 <= x2 < 8 and 0 <= y2 < 8):
            return False
        # Misma posición
        if x1 == x2 and y1 == y2:
            return False
        # Movimiento válido solo en fila o columna
        if x1 != x2 and y1 != y2:
            return False

        # Revisar obstáculos
        if x1 == x2:  # Moverse en columna
            paso = 1 if y2 > y1 else -1
            for j in range(y1 + paso, y2, paso):
                if tablero[x1][j] != " ":
                    return False
        else:  # Moverse en fila
            paso = 1 if x2 > x1 else -1
            for i in range(x1 + paso, x2, paso):
                if tablero[i][y1] != " ":
                    return False

        return True
