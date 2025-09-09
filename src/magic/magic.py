class Magic:
    """
    Clase con métodos para juegos matemáticos, secuencias especiales y algoritmos numéricos.
    Incluye implementaciones de Fibonacci, números perfectos, triangulo de pascal etc.
    """
    
    def fibonacci(self, n):
        """
        Calcula el n-ésimo número de la secuencia de Fibonacci.
        
        Args:
            n (int): Posición en la secuencia (empezando desde 0)
            
        Returns:
            int: El n-ésimo número de Fibonacci
        """
        if n < 0:
            raise ValueError("n debe ser un número no negativo")
        if n == 0:
            return 0
        elif n == 1:
            return 1
        
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    def secuencia_fibonacci(self, n):
        """
        Genera los primeros n números de la secuencia de Fibonacci.
        
        Args:
            n (int): Cantidad de números a generar
            
        Returns:
            list: Lista con los primeros n números de Fibonacci
        """
        if n <= 0:
            return []
        elif n == 1:
            return [0]
        elif n == 2:
            return [0, 1]
        
        secuencia = [0, 1]
        for i in range(2, n):
            secuencia.append(secuencia[i-1] + secuencia[i-2])
        return secuencia
    
    def es_primo(self, n):
        """
        Verifica si un número es primo.
        
        Args:
            n (int): Número a verificar
            
        Returns:
            bool: True si n es primo, False en caso contrario
        """
        if n <= 1:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        # Verificar divisores hasta la raíz cuadrada de n
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    def generar_primos(self, n):
        """
        Genera una lista de números primos hasta n.
        
        Args:
            n (int): Límite superior para generar primos
            
        Returns:
            list: Lista de números primos hasta n
        """
        if n < 2:
            return []
        
        # Criba de Eratóstenes
        es_primo = [True] * (n + 1)
        es_primo[0] = es_primo[1] = False
        
        for i in range(2, int(n**0.5) + 1):
            if es_primo[i]:
                for j in range(i*i, n + 1, i):
                    es_primo[j] = False
        
        return [i for i, primo in enumerate(es_primo) if primo]
    
    def es_numero_perfecto(self, n):
        """
        Verifica si un número es perfecto (igual a la suma de sus divisores propios).
        
        Args:
            n (int): Número a verificar
            
        Returns:
            bool: True si n es un número perfecto, False en caso contrario
        """
        if n <= 1:
            return False
        
        suma_divisores = 1  # 1 siempre es divisor
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                suma_divisores += i
                if i != n // i:  # Evitar contar dos veces el mismo divisor para cuadrados perfectos
                    suma_divisores += n // i
        
        return suma_divisores == n
    
    def triangulo_pascal(self, filas):
        """
        Genera las primeras n filas del triángulo de Pascal.
        
        Args:
            filas (int): Número de filas a generar
            
        Returns:
            list: Lista de listas que representa el triángulo de Pascal
        """
        if filas <= 0:
            return []
        
        triangulo = [[1]]
        for i in range(1, filas):
            fila_anterior = triangulo[-1]
            nueva_fila = [1]
            for j in range(1, i):
                nueva_fila.append(fila_anterior[j-1] + fila_anterior[j])
            nueva_fila.append(1)
            triangulo.append(nueva_fila)
        
        return triangulo
    
    def factorial(self, n):
        """
        Calcula el factorial de un número.
        
        Args:
            n (int): Número para calcular su factorial
            
        Returns:
            int: El factorial de n
        """
        if n < 0:
            raise ValueError("El factorial no está definido para números negativos")
        if n == 0:
            return 1
        
        resultado = 1
        for i in range(1, n + 1):
            resultado *= i
        return resultado
    
    def mcd(self, a, b):
        """
        Calcula el máximo común divisor de dos números.
        
        Args:
            a (int): Primer número
            b (int): Segundo número
            
        Returns:
            int: El máximo común divisor de a y b
        """
        # Algoritmo de Euclides
        while b != 0:
            a, b = b, a % b
        return abs(a)
    
    def mcm(self, a, b):
        """
        Calcula el mínimo común múltiplo de dos números.
        
        Args:
            a (int): Primer número
            b (int): Segundo número
            
        Returns:
            int: El mínimo común múltiplo de a y b
        """
        return abs(a * b) // self.mcd(a, b) if a != 0 and b != 0 else 0
    
    def suma_digitos(self, n):
        """
        Calcula la suma de los dígitos de un número.
        
        Args:
            n (int): Número para sumar sus dígitos
            
        Returns:
            int: La suma de los dígitos de n
        """
        return sum(int(digito) for digito in str(abs(n)))
    
    def es_numero_armstrong(self, n):
        """
        Verifica si un número es de Armstrong (igual a la suma de sus dígitos elevados a la potencia del número de dígitos).
        
        Args:
            n (int): Número a verificar
            
        Returns:
            bool: True si n es un número de Armstrong, False en caso contrario
        """
        if n < 0:
            return False
        
        digitos = [int(d) for d in str(n)]
        num_digitos = len(digitos)
        suma = sum(d ** num_digitos for d in digitos)
        return suma == n
    
    def es_cuadrado_magico(self, matriz):
        """
        Verifica si una matriz es un cuadrado mágico (suma igual en filas, columnas y diagonales).
        
        Args:
            matriz (list): Lista de listas que representa una matriz cuadrada
            
        Returns:
            bool: True si es un cuadrado mágico, False en caso contrario
        """
        if not matriz or len(matriz) != len(matriz[0]):
            return False
        
        n = len(matriz)
        suma_objetivo = sum(matriz[0])
        
        # Verificar filas
        for fila in matriz:
            if sum(fila) != suma_objetivo:
                return False
        
        # Verificar columnas
        for j in range(n):
            suma_columna = sum(matriz[i][j] for i in range(n))
            if suma_columna != suma_objetivo:
                return False
        
        # Verificar diagonal principal
        suma_diag_principal = sum(matriz[i][i] for i in range(n))
        if suma_diag_principal != suma_objetivo:
            return False
        
        # Verificar diagonal secundaria
        suma_diag_secundaria = sum(matriz[i][n-1-i] for i in range(n))
        if suma_diag_secundaria != suma_objetivo:
            return False
        
        return True
    
    # Métodos adicionales útiles
    def numeros_perfectos_hasta(self, limite):
        """Genera números perfectos hasta el límite dado"""
        return [n for n in range(2, limite + 1) if self.es_numero_perfecto(n)]
    
    def numeros_armstrong_hasta(self, limite):
        """Genera números de Armstrong hasta el límite dado"""
        return [n for n in range(limite + 1) if self.es_numero_armstrong(n)]