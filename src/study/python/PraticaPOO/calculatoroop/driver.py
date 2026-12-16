from calculator import Calculator

# Gestor de casos de prueba
test_case = input()

if test_case == "constructor_test":
    # Prueba la creación de la calculadora y su estado inicial
    calc = Calculator()
    print(f"Initial result: {calc.get_result()}")
    print("Calculator created successfully")

elif test_case == "addition_test":
    # Prueba la funcionalidad de suma
    calc = Calculator()
    result1 = calc.add(10)
    print(f"After adding 10: {result1}")
    result2 = calc.add(5)
    print(f"After adding 5: {result2}")
    print(f"Final result: {calc.get_result()}")

elif test_case == "subtraction_test":
    # Prueba la funcionalidad de resta
    calc = Calculator()
    calc.add(20)  # Comienza con 20
    result1 = calc.subtract(8)
    print(f"After subtracting 8 from 20: {result1}")
    result2 = calc.subtract(2)
    print(f"After subtracting 2: {result2}")
    print(f"Final result: {calc.get_result()}")

elif test_case == "multiplication_test":
    # Prueba la funcionalidad de multiplicación
    calc = Calculator()
    calc.add(5)  # Comienza con 5
    result1 = calc.multiply(4)
    print(f"After multiplying by 4: {result1}")
    result2 = calc.multiply(2)
    print(f"After multiplying by 2: {result2}")
    print(f"Final result: {calc.get_result()}")

elif test_case == "division_test":
    # Prueba la funcionalidad de división
    calc = Calculator()
    calc.add(100)  # Comienza con 100
    result1 = calc.divide(4)
    print(f"After dividing by 4: {result1}")
    result2 = calc.divide(5)
    print(f"After dividing by 5: {result2}")
    print(f"Final result: {calc.get_result()}")

elif test_case == "division_by_zero_test":
    # Prueba el manejo de errores al dividir entre cero
    calc = Calculator()
    calc.add(50)
    print(f"Initial value: {calc.get_result()}")
    result = calc.divide(0)  # Debería mostrar un mensaje de error
    print(f"Result after division by zero: {result}")
    print(f"Value unchanged: {calc.get_result()}")

elif test_case == "clear_test":
    # Prueba la funcionalidad de clear
    calc = Calculator()
    calc.add(25)
    calc.multiply(3)
    print(f"Before clear: {calc.get_result()}")
    result = calc.clear()
    print(f"After clear: {result}")
    print(f"Current result: {calc.get_result()}")

elif test_case == "comprehensive_test":
    # Prueba todas las operaciones en secuencia
    calc = Calculator()
    
    # Realiza una serie de operaciones
    calc.add(10)        # result = 10
    calc.multiply(3)    # result = 30
    calc.subtract(5)    # result = 25
    calc.divide(5)      # result = 5
    
    print(f"After sequence of operations: {calc.get_result()}")
    
    # Prueba el manejo de errores
    calc.divide(0)      # Debería mostrar un error
    print(f"After division by zero attempt: {calc.get_result()}")
    
    # Borra el resultado y empieza de nuevo
    calc.clear()
    calc.add(100)
    print(f"After clear and add 100: {calc.get_result()}")

else:
    print("Unknown test case")
