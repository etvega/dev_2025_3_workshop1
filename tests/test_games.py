import pytest
from src.games.games import Games

class TestGames:
    def setup_method(self):
        self.games = Games()

    def test_piedra_papel_tijera(self):
        # Empates
        assert self.games.piedra_papel_tijera("piedra", "piedra") == "empate"
        assert self.games.piedra_papel_tijera("papel", "papel") == "empate"
        assert self.games.piedra_papel_tijera("tijera", "tijera") == "empate"

        # Victorias jugador1
        assert self.games.piedra_papel_tijera("piedra", "tijera") == "jugador1"
        assert self.games.piedra_papel_tijera("papel", "piedra") == "jugador1"
        assert self.games.piedra_papel_tijera("tijera", "papel") == "jugador1"

        # Victorias jugador2
        assert self.games.piedra_papel_tijera("tijera", "piedra") == "jugador2"
        assert self.games.piedra_papel_tijera("piedra", "papel") == "jugador2"
        assert self.games.piedra_papel_tijera("papel", "tijera") == "jugador2"

        # Mayúsculas / minúsculas
        assert self.games.piedra_papel_tijera("PIEDRA", "tijera") == "jugador1"
        assert self.games.piedra_papel_tijera("Papel", "PIEDRA") == "jugador1"

        # Valores inválidos
        assert self.games.piedra_papel_tijera("piedra", "invalid") == "invalid"
        assert self.games.piedra_papel_tijera("invalid", "papel") == "invalid"

    def test_adivinar_numero_pista(self):
        # Correcto
        assert self.games.adivinar_numero_pista(50, 50) == "correcto"

        # Muy alto
        assert self.games.adivinar_numero_pista(50, 75) == "muy alto"

        # Muy bajo
        assert self.games.adivinar_numero_pista(50, 25) == "muy bajo"

    def test_ta_te_ti_ganador(self):
        # Victoria fila
        tablero_fila1 = [["X", "X", "X"], ["O", "O", " "], [" ", " ", " "]]
        assert self.games.ta_te_ti_ganador(tablero_fila1) == "X"

        # Victoria columna
        tablero_col1 = [["X", "O", " "], ["X", "O", " "], ["X", " ", " "]]
        assert self.games.ta_te_ti_ganador(tablero_col1) == "X"

        # Diagonal
        tablero_diag1 = [["X", "O", " "], ["O", "X", " "], [" ", " ", "X"]]
        assert self.games.ta_te_ti_ganador(tablero_diag1) == "X"

        # Empate
        tablero_empate = [["X", "O", "X"], ["O", "X", "O"], ["O", "X", "O"]]
        assert self.games.ta_te_ti_ganador(tablero_empate) == "empate"

        # Continua
        tablero_continua = [["X", "O", " "], [" ", "X", " "], [" ", " ", " "]]
        assert self.games.ta_te_ti_ganador(tablero_continua) == "continua"

    def test_generar_combinacion_mastermind(self):
        colores = ["rojo", "azul", "verde", "amarillo"]
        combinacion = self.games.generar_combinacion_mastermind(4, colores)
        assert len(combinacion) == 4
        for c in combinacion:
            assert c in colores

    def test_validar_movimiento_torre_ajedrez(self):
        tablero_vacio = [[" " for _ in range(8)] for _ in range(8)]

        # Movimientos válidos
        assert self.games.validar_movimiento_torre_ajedrez(0, 0, 0, 7, tablero_vacio)
        assert self.games.validar_movimiento_torre_ajedrez(0, 0, 7, 0, tablero_vacio)

        # Movimiento inválido (diagonal)
        assert not self.games.validar_movimiento_torre_ajedrez(0, 0, 1, 1, tablero_vacio)

        # Misma posición inválida
        assert not self.games.validar_movimiento_torre_ajedrez(4, 4, 4, 4, tablero_vacio)

        # Movimiento fuera del tablero inválido
        assert not self.games.validar_movimiento_torre_ajedrez(0, 0, 0, 8, tablero_vacio)
