from bank_account import BankAccount

# Gestor de casos de prueba
test_case = input()

if test_case == "account_creation":
    # Probar la creación de la cuenta
    account = BankAccount("Alice", 1000)
    print(f"Owner: {account.owner_name}")
    print(f"Initial balance: ${account.balance}")
    print(f"Interest rate: {BankAccount.interest_rate * 100}%")

elif test_case == "deposit_method":
    # Probar la funcionalidad de depósito
    account = BankAccount("Bob", 500)
    print(f"Initial balance: ${account.balance}")
    
    # Depósito válido
    result = account.deposit(300)
    print(f"Deposit result: {result}")
    print(f"New balance: ${account.balance}")
    
    # Depósito no válido
    result = account.deposit(-50)
    print(f"Negative deposit result: {result}")
    print(f"Balance after invalid deposit: ${account.balance}")

elif test_case == "withdraw_method":
    # Probar la funcionalidad de retirada
    account = BankAccount("Charlie", 1000)
    
    # Retirada válida
    result = account.withdraw(400)
    print(f"Withdrawal result: {result}")
    print(f"Balance after withdrawal: ${account.balance}")
    
    # Retirada no válida (negativa)
    result = account.withdraw(-50)
    print(f"Negative withdrawal result: {result}")
    
    # Retirada no válida (supera el saldo)
    result = account.withdraw(1000)
    print(f"Excessive withdrawal result: {result}")
    print(f"Final balance: ${account.balance}")

elif test_case == "property_access":
    # Probar el acceso a las propiedades y su protección
    account = BankAccount("Dave", 800)
    
    print(f"Owner via property: {account.owner_name}")
    print(f"Balance via property: ${account.balance}")
    
    # Intentar establecer el saldo (debe usarse el setter)
    account.balance = 1200
    print(f"Balance after valid setter: ${account.balance}")
    
    # Intentar establecer un saldo no válido
    account.balance = -500
    print(f"Balance after invalid setter: ${account.balance}")
    
    # Intenta acceder directamente a los atributos privados (debería fallar)
    try:
        print(account.__owner_name)
    except AttributeError:
        print("Cannot access private owner_name directly")

elif test_case == "apply_interest":
    # Prueba la aplicación de intereses
    account = BankAccount("Eve", 2000)
    
    # Comprueba el saldo original
    print(f"Initial balance: ${account.balance}")
    
    # Aplica los intereses
    interest_earned = account.apply_interest()
    expected_interest = 2000 * 0.02
    
    print(f"Interest earned: ${interest_earned}")
    print(f"New balance after interest: ${account.balance}")
    print(f"Interest calculation correct: {interest_earned == expected_interest}")

elif test_case == "display_info":
    # Prueba el formato del método display_info
    account = BankAccount("Frank", 1500)
    
    # Modifica la tasa de interés para probar la variable de clase
    original_rate = BankAccount.interest_rate
    BankAccount.interest_rate = 0.03
    
    print("Display info output:")
    account.display_info()
    
    # Restablece la tasa original
    BankAccount.interest_rate = original_rate

elif test_case == "original_test_case":
    # Ejecuta el código de prueba original del desafío
    account = BankAccount("Coddy", 1000)

    # Realiza operaciones
    account.deposit(500)
    account.withdraw(200)
    account.apply_interest()

    # Muestra la información de la cuenta
    account.display_info()

    # Prueba la validación del setter
    account.balance = 5000
    print(f"Balance after setter: ${account.balance}")

    # Prueba la validación de las retiradas
    account.withdraw(10000)
    print(f"Final balance: ${account.balance}")


#-------------the-first-test--------------------
# # TODO: Importa la clase BankAccount de bank_account.py
# from bank_account import BankAccount

# # TODO: Crea dos cuentas con estos datos exactos:
# # - account1: titular "Alice Smith" con un saldo de $1000
# account1 = BankAccount("Alice Smith", 1000)
# # - account2: titular "Bob Jones" con un saldo de $2000
# account2 = BankAccount("Bob Jones", 2000)
# # TODO: Llama a display_info() para ambas cuentas
# account1.display_info()
# account2.display_info()
# # TODO: Cambia la variable de clase interest_rate a 0.03 (3%)
# # Usa este formato: BankAccount.interest_rate = 0.03
# BankAccount.interest_rate = 0.03
# # TODO: Imprime el texto "After interest rate change:"
# print("After interest rate change:")
# # TODO: Llama de nuevo a display_info() para ambas cuentas para mostrar que las dos tienen la nueva tasa de interés
# account1.display_info()
# account2.display_info()