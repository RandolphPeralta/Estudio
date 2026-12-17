# TODO: Importa la clase BankAccount de bank_account.py
from bank_account import BankAccount

# TODO: Crea dos cuentas con estos datos exactos:
# - account1: titular "Alice Smith" con un saldo de $1000
account1 = BankAccount("Alice Smith", 1000)
# - account2: titular "Bob Jones" con un saldo de $2000
account2 = BankAccount("Bob Jones", 2000)
# TODO: Llama a display_info() para ambas cuentas
account1.display_info()
account2.display_info()
# TODO: Cambia la variable de clase interest_rate a 0.03 (3%)
# Usa este formato: BankAccount.interest_rate = 0.03
BankAccount.interest_rate = 0.03
# TODO: Imprime el texto "After interest rate change:"
print("After interest rate change:")
# TODO: Llama de nuevo a display_info() para ambas cuentas para mostrar que las dos tienen la nueva tasa de interés
account1.display_info()
account2.display_info()