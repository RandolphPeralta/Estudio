class BankAccount:
    # TODO: Añade la variable de clase interest_rate establecida en 0.02 (2%)
    interest_rate = 0.02
    
    def __init__(self, account_holder, balance):
        # TODO: Inicializa las variables de instancia:
        # - account_holder: el nombre del titular de la cuenta
        # - balance: el saldo de la cuenta
        self.account_holder = account_holder
        self.balance = balance
    
    def display_info(self):
        # TODO: Muestra la información de la cuenta exactamente con este formato:
        # "Account: [account_holder]"
        # "Balance: $[balance]"
        # "Interest Rate: [interest_rate]%"
        # No olvides multiplicar interest_rate por 100 para mostrarlo como porcentaje
        # Añade una línea en blanco después de la información
        print(f"Account: {self.account_holder}")
        print(f"Balance: ${self.balance}")
        print(f"Interest Rate: {self.interest_rate*100}%")