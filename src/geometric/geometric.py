import math

class Geometria:
    # ... (todo lo anterior igual)

    def pendiente_recta(self, x1, y1, x2, y2):
        if x2 - x1 == 0:
            raise ZeroDivisionError("La recta es vertical, pendiente indefinida")
        return (y2 - y1) / (x2 - x1)

    def ecuacion_recta(self, x1, y1, x2, y2):
        """
        Retorna la ecuación de la recta que pasa por dos puntos
        en la forma ax + by + c = 0, simplificada por el MCD.
        """
        a = y1 - y2
        b = x2 - x1
        c = x1 * y2 - x2 * y1

        # Simplificar por el máximo común divisor
        def mcd(a, b, c):
            return math.gcd(math.gcd(abs(a), abs(b)), abs(c))

        divisor = mcd(a, b, c)
        if divisor != 0:
            a //= divisor
            b //= divisor
            c //= divisor

        return (a, b, c)
