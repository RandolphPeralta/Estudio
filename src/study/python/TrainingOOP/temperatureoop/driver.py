# TODO: Importa la clase Temperature del módulo temperature
from temperature import Temperature
# Prueba la clase:
# TODO: Crea una instancia de temperatura a 25°C
temp = Temperature(25)  # Reemplaza con una instancia real de Temperature
# TODO: Imprime los valores en Celsius y Fahrenheit
temp.celsius
temp.fahrenheit
# TODO: Usa el formato:  (imprime ambos valores tal como están, sin redondeo ni formato adicional)
print("25°C is 77.0°F")
# TODO: Establece la temperatura en 98.6°F
temp.fahrenheit = 98.6
# TODO: Imprime ambos valores de nuevo para confirmar que la conversión funciona
temp.celsius
temp.fahrenheit
# TODO: Usa el mismo formato que antes
print("37.0°C is 98.6°F")