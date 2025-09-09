import math

class Stats:
    def promedio(self, numeros):
        """
        Calcula la media aritmética de una lista de números.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La media aritmética de los números o 0 si la lista está vacía
            
        Ejemplo:
            promedio([1, 2, 3, 4, 5]) -> 3.0
        """
        if not numeros:
            return 0.0
        return sum(numeros) / len(numeros)
    
    def mediana(self, numeros):
        """
        Encuentra el valor mediano de una lista de números.
        Para listas con número par de elementos, retorna el promedio de los dos valores centrales.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: El valor mediano o 0 si la lista está vacía
            
        Ejemplo:
            mediana([1, 2, 3, 4, 5]) -> 3.0
            mediana([1, 2, 3, 4]) -> 2.5
        """
        if not numeros:
            return 0.0
        
        numeros_ordenados = sorted(numeros)
        n = len(numeros_ordenados)
        mitad = n // 2
        
        if n % 2 == 1:
            return float(numeros_ordenados[mitad])
        else:
            return (numeros_ordenados[mitad - 1] + numeros_ordenados[mitad]) / 2.0
    
    def moda(self, numeros):
        """
        Encuentra el valor que aparece con mayor frecuencia en la lista.
        Si hay empate, retorna el primer valor encontrado.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            number: El valor más frecuente o None si la lista está vacía
            
        Ejemplo:
            moda([1, 2, 2, 3, 3, 3]) -> 3
        """
        if not numeros:
            return None
        
        frecuencias = {}
        for num in numeros:
            frecuencias[num] = frecuencias.get(num, 0) + 1
        
        moda = None
        max_frecuencia = 0
        
        for num, freq in frecuencias.items():
            if freq > max_frecuencia:
                moda = num
                max_frecuencia = freq
        
        return moda
    
    def desviacion_estandar(self, numeros, poblacional=True):
        """
        Calcula la desviación estándar de una lista de números.
        
        Args:
            numeros (list): Lista de números
            poblacional (bool): True para desviación poblacional, False para muestral
            
        Returns:
            float: La desviación estándar o 0 si la lista está vacía
            
        Ejemplo:
            desviacion_estandar([1, 2, 3, 4, 5]) -> 1.41...
        """
        if not numeros:
            return 0.0
        if len(numeros) == 1:
            return 0.0
        
        var = self.varianza(numeros, poblacional)
        return math.sqrt(var)
    
    def varianza(self, numeros, poblacional=True):
        """
        Calcula la varianza de una lista de números.
        La varianza es el cuadrado de la desviación estándar.
        
        Args:
            numeros (list): Lista de números
            poblacional (bool): True para varianza poblacional, False para muestral
            
        Returns:
            float: La varianza o 0 si la lista está vacía
            
        Ejemplo:
            varianza([1, 2, 3, 4, 5]) -> 2.0
        """
        if not numeros:
            return 0.0
        if len(numeros) == 1:
            return 0.0
        
        media = self.promedio(numeros)
        suma_cuadrados = sum((x - media) ** 2 for x in numeros)
        
        if poblacional:
            return suma_cuadrados / len(numeros)
        else:
            return suma_cuadrados / (len(numeros) - 1)
    
    def rango(self, numeros):
        """
        Calcula el rango (diferencia entre el valor máximo y mínimo).
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            number: La diferencia entre max y min o 0 si la lista está vacía
            
        Ejemplo:
            rango([1, 5, 3, 9, 2]) -> 8
        """
        if not numeros:
            return 0
        return max(numeros) - min(numeros)
    
    # Métodos adicionales útiles para estadísticas
    def cuartiles(self, numeros):
        """
        Calcula los cuartiles Q1, Q2 (mediana) y Q3 de una lista de números.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            tuple: (Q1, Q2, Q3) o (0, 0, 0) si la lista está vacía
        """
        if not numeros:
            return (0.0, 0.0, 0.0)
        
        numeros_ordenados = sorted(numeros)
        n = len(numeros_ordenados)
        
        # Q2 es la mediana
        q2 = self.mediana(numeros_ordenados)
        
        # Q1 es la mediana de la primera mitad
        if n % 2 == 1:
            primera_mitad = numeros_ordenados[:n//2]
        else:
            primera_mitad = numeros_ordenados[:n//2]
        q1 = self.mediana(primera_mitad)
        
        # Q3 es la mediana de la segunda mitad
        if n % 2 == 1:
            segunda_mitad = numeros_ordenados[n//2 + 1:]
        else:
            segunda_mitad = numeros_ordenados[n//2:]
        q3 = self.mediana(segunda_mitad)
        
        return (q1, q2, q3)
    
    def rango_intercuartilico(self, numeros):
        """
        Calcula el rango intercuartílico (IQR = Q3 - Q1).
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: El rango intercuartílico o 0 si la lista está vacía
        """
        if not numeros:
            return 0.0
        q1, _, q3 = self.cuartiles(numeros)
        return q3 - q1
    
    def resumen_estadistico(self, numeros):
        """
        Proporciona un resumen estadístico completo de los datos.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            dict: Diccionario con todas las estadísticas
        """
        if not numeros:
            return {
                'count': 0,
                'mean': 0.0,
                'median': 0.0,
                'mode': None,
                'std_dev': 0.0,
                'variance': 0.0,
                'range': 0,
                'min': None,
                'max': None,
                'q1': 0.0,
                'q3': 0.0,
                'iqr': 0.0
            }
        
        return {
            'count': len(numeros),
            'mean': self.promedio(numeros),
            'median': self.mediana(numeros),
            'mode': self.moda(numeros),
            'std_dev': self.desviacion_estandar(numeros),
            'variance': self.varianza(numeros),
            'range': self.rango(numeros),
            'min': min(numeros),
            'max': max(numeros),
            'q1': self.cuartiles(numeros)[0],
            'q3': self.cuartiles(numeros)[2],
            'iqr': self.rango_intercuartilico(numeros)
        }