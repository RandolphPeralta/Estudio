class Calculator:
    def __init__(self):
        # TODO: Inicializa el atributo result a 0
        self.result = 0
        
    def add(self, number):
        # TODO: Suma number a result y devuelve el nuevo valor de result
        self.result += number
        return self.result
    
    def subtract(self, number):
        # TODO: Resta number de result y devuelve el nuevo valor de result
        self.result -= number
        return self.result
    
    def multiply(self, number):
        # TODO: Multiplica result por number y devuelve el nuevo valor de result
        self.result *= number
        return self.result
    
    def divide(self, number):
        # TODO:
        # Comprueba si number es 0
        # Si lo es, muestra un mensaje de error y devuelve result sin modificar
        # De lo contrario, divide result entre number y devuelve el nuevo valor de result
        if number == 0:
            print("Error: Division by zero")
            return self.result
        else:
            self.result /= number
            return self.result
        
    
    def clear(self):
        # TODO: Restablece result a 0 y devuélvelo
        self.result = 0
        return self.result
    
    def get_result(self):
        # TODO: Devuelve el valor actual de result
        return self.result