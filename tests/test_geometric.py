import math

class Geometria:
    # Área y perímetro de rectángulo
    def area_rectangulo(self, base, altura):
        return base * altura

    def perimetro_rectangulo(self, base, altura):
        return 2 * (base + altura)

    # Área y perímetro de círculo
    def area_circulo(self, radio):
        return math.pi * radio ** 2

    def perimetro_circulo(self, radio):
        return 2 * math.pi * radio

    # Área y perímetro de triángulo
    def area_triangulo(self, base, altura):
        return (base * altura) / 2

    def perimetro_triangulo(self, a, b, c):
        return a + b + c

    def es_triangulo_valido(self, a, b, c):
        return a > 0 and b > 0 and c > 0 and (a + b > c and a + c > b and b + c > a)

    # Área trapecio
    def area_trapecio(self, base_mayor, base_menor, altura):
        return ((base_mayor + base_menor) * altura) / 2

    # Área rombo
    def area_rombo(self, d1, d2):
        return (d1 * d2) / 2

    # Pentágono regular
    def area_pentagono_regular(self, lado, apotema):
        perimetro = 5 * lado
        return (perimetro * apotema) / 2

    def perimetro_pentagono_regular(self, lado):
        return 5 * lado

    # Hexágono regular
    def area_hexagono_regular(self, lado, apotema):
        perimetro = 6 * lado
        return (perimetro * apotema) / 2

    def perimetro_hexagono_regular(self, lado):
        return 6 * lado

    # Cubo
    def volumen_cubo(self, lado):
        return lado ** 3

    def area_superficie_cubo(self, lado):
        return 6 * lado ** 2

    # Esfera
    def volumen_esfera(self, radio):
        return (4 / 3) * math.pi * radio ** 3

    def area_superficie_esfera(self, radio):
        return 4 * math.pi * radio ** 2

    # Cilindro
    def volumen_cilindro(self, radio, altura):
        return math.pi * radio ** 2 * altura

    def area_superficie_cilindro(self, radio, altura):
        return 2 * math.pi * radio * (radio + altura)

    # Distancia entre puntos
    def distancia_entre_puntos(self, x1, y1, x2, y2):
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    # Punto medio
    def punto_medio(self, x1, y1, x2, y2):
        return ((x1 + x2) / 2, (y1 + y2) / 2)

    # Pendiente de recta
    def pendiente_recta(self, x1, y1, x2, y2):
        if x2 - x1 == 0:
            raise ZeroDivisionError("La recta es vertical, pendiente indefinida")
        return (y2 - y1) / (x2 - x1)

    # Ecuación de recta en forma ax + by + c = 0
    def ecuacion_recta(self, x1, y1, x2, y2):
        a = y1 - y2
        b = x2 - x1
        c = x1 * y2 - x2 * y1

        # Simplificar con el MCD
        def mcd(a, b, c):
            return math.gcd(math.gcd(abs(a), abs(b)), abs(c))

        divisor = mcd(a, b, c)
        if divisor != 0:
            a //= divisor
            b //= divisor
            c //= divisor

        return (a, b, c)

    # Polígono regular
    def area_poligono_regular(self, n, lado, apotema):
        perimetro = n * lado
        return (perimetro * apotema) / 2

    def perimetro_poligono_regular(self, n, lado):
        return n * lado
