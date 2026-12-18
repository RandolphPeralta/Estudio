class Temperature:
    def __init__(self, celsius):
        # Almacena la temperatura, pero usa el setter para validarla
        self.celsius = celsius
    
    # TODO: Crea un decorador de propiedad para celsius que devuelva self._celsius
    @property
    def celsius(self):
        return self._celsius
    # TODO: Crea un celsius.setter que valide que la temperatura esté por encima del cero absoluto (-273.15°C)
    # TODO: Si value < -273.15, lanza ValueError con el mensaje "Temperature cannot be below absolute zero (-273.15°C)"
    # TODO: De lo contrario, asigna value a self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise("Temperature cannot be below absolute zero (-273.15°C)")
        else:
            self._celsius = value

    # TODO: Crea un decorador de propiedad para fahrenheit que convierta de Celsius a Fahrenheit
    # TODO: Devuelve self.celsius * 9 / 5 + 32 (en este orden: (9/5) o 1.8 da 98.60000000000001)
    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    # TODO: Crea un fahrenheit.setter que convierta de Fahrenheit a Celsius
    # TODO: Calcula (value - 32) * 5 / 9 (en este orden: dividir entre 1.8 da 36.99999999999999)
    # TODO: Asigna este valor convertido a self.celsius (esto usará tu setter de celsius para la validación)
    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9
        return self.celsius
    