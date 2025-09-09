class Logica:
    """
    Clase con métodos para realizar operaciones de lógica booleana y algoritmos.
    """
    
    def AND(self, a, b):
        """
        Implementa la operación lógica AND.
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de a AND b
        """
        return a and b
    
    def OR(self, a, b):
        """
        Implementa la operación lógica OR.
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de a OR b
        """
        return a or b
    
    def NOT(self, a):
        """
        Implementa la operación lógica NOT.
        
        Args:
            a (bool): Valor booleano
            
        Returns:
            bool: Resultado de NOT a
        """
        return not a
    
    def XOR(self, a, b):
        """
        Implementa la operación lógica XOR (OR exclusivo).
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de a XOR b
        """
        return a != b
    
    def NAND(self, a, b):
        """
        Implementa la operación lógica NAND (NOT AND).
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de a NAND b
        """
        return not (a and b)
    
    def NOR(self, a, b):
        """
        Implementa la operación lógica NOR (NOT OR).
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de a NOR b
        """
        return not (a or b)
    
    def XNOR(self, a, b):
        """
        Implementa la operación lógica XNOR (NOT XOR).
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de a XNOR b
        """
        return a == b
    
    def implicacion(self, a, b):
        """
        Implementa la operación lógica de implicación (a -> b).
        Equivale a: NOT a OR b
        
        Args:
            a (bool): Primer valor booleano (antecedente)
            b (bool): Segundo valor booleano (consecuente)
            
        Returns:
            bool: Resultado de la implicación
        """
        return (not a) or b
    
    def bi_implicacion(self, a, b):
        """
        Implementa la operación lógica de bi-implicación (a <-> b).
        Equivale a: (a -> b) AND (b -> a)
        
        Args:
            a (bool): Primer valor booleano
            b (bool): Segundo valor booleano
            
        Returns:
            bool: Resultado de la bi-implicación
        """
        return (self.implicacion(a, b) and self.implicacion(b, a))
    
    # Métodos adicionales útiles para tablas de verdad y evaluaciones
    def tabla_verdad_binaria(self, operacion):
        """
        Genera la tabla de verdad para una operación binaria.
        
        Args:
            operacion (function): Función que toma dos booleanos y devuelve un booleano
            
        Returns:
            list: Lista de tuplas con (a, b, resultado)
        """
        valores = [True, False]
        tabla = []
        for a in valores:
            for b in valores:
                resultado = operacion(a, b)
                tabla.append((a, b, resultado))
        return tabla
    
    def evaluar_expresion(self, expresion, valores):
        """
        Evalúa una expresión lógica con los valores dados.
        
        Args:
            expresion (str): Expresión lógica (ej: "a AND b OR NOT c")
            valores (dict): Diccionario con valores para las variables
            
        Returns:
            bool: Resultado de la expresión
        """
        # Reemplazar variables con sus valores
        for variable, valor in valores.items():
            expresion = expresion.replace(variable, str(valor))
        
        # Reemplazar operadores lógicos con operadores Python
        expresion = expresion.replace("AND", "and")
        expresion = expresion.replace("OR", "or")
        expresion = expresion.replace("NOT", "not")
        expresion = expresion.replace("XOR", "!=")
        expresion = expresion.replace("NAND", "not (a and b)")  # Necesita más procesamiento
        expresion = expresion.replace("NOR", "not (a or b)")    # Necesita más procesamiento
        
        # Evaluar la expresión
        try:
            return eval(expresion)
        except:
            raise ValueError("Expresión lógica inválida")