class BankAccount:
    # TODO: Define la variable de clase para la tasa de interés (2% = 0.02)
    interest_rate = 0.02
    
    def __init__(self, owner_name: str, initial_balance: float):
        """Initialize a new bank account.
        
        Args:
            owner_name (str): Name of the account owner
            initial_balance (float): Starting balance for the account
        
        TODO:
        - Store owner_name as private attribute (__owner_name)
        - Validate that initial_balance is not negative
        - If negative, raise ValueError with message "Initial balance cannot be negative"
        - Store initial_balance as private attribute (__balance)
        """
        self.__owner_name = owner_name
        self.__balance = initial_balance
    
    @property
    def owner_name(self):
        """Get the account owner's name.
        
        TODO: Return the private __owner_name attribute
        """
        return self.__owner_name
    
    @property
    def balance(self):
        """Get the current account balance.
        
        TODO: Return the private __balance attribute
        """
        return self.__balance
    
    @balance.setter
    def balance(self, value: float):
        """Set the account balance with validation.
        
        Args:
            value (float): New balance value
        
        TODO:
        - Check if value is negative
        - If negative, print exactly: "Balance cannot be negative"
        - If negative, return without setting the balance
        - Otherwise, set __balance to the new value
        """
        if value<0:
            print("Balance cannot be negative")
        else:
            self.__balance = value
    
    def deposit(self, amount: float):
        """Deposit money into the account.
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            bool: True if successful, False if failed
        
        TODO:
        - Check if amount is <= 0
        - If invalid, print exactly: "Deposit amount must be positive"
        - If invalid, return False
        - Otherwise, add amount to __balance and return True
        """
        if amount <= 0:
            print("Deposit amount must be positive")
            return False
        else:
            self.__balance += amount
            return True
    
    def withdraw(self, amount: float):
        """Withdraw money from the account.
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            bool: True if successful, False if failed
        
        TODO:
        - Check if amount is <= 0
        - If invalid, print exactly: "Withdrawal amount must be positive"
        - If invalid, return False
        - Check if amount > current balance
        - If insufficient funds, print exactly: "Insufficient funds"
        - If insufficient funds, return False
        - Otherwise, subtract amount from __balance and return True
        """
        if amount <= 0:
            print("Withdrawal amount must be positive")
            return False
        elif amount > self.__balance:
            print("Insufficient funds")
            return False
        else:
            self. __balance -= amount
            return True 
    
    def apply_interest(self):
        """Apply interest to the current balance.
        
        Returns:
            float: The interest amount that was added
        
        TODO:
        - Calculate interest: __balance * interest_rate
        - Add the interest to __balance
        - Return the interest amount
        """
        interest = self.__balance * self.interest_rate
        self.__balance +=  interest
        return interest
    
    def display_info(self):
        """Display account information.
        
        TODO: Print the following format exactly:
        Account Owner: {owner_name}
        Balance: ${balance}
        Interest Rate: {interest_rate_as_percentage}%
        
        Example output:
        Account Owner: John Doe
        Balance: $1000.0
        Interest Rate: 2.0%
        """
        interest_rate_as_percentage = self.interest_rate*100
        print(f"Account Owner: {self.owner_name}")
        print(f"Balance: ${self.balance}")
        print(f"Interest Rate: {interest_rate_as_percentage}%")

#------------the-first-test-----------------
# class BankAccount:
#     # TODO: Añade la variable de clase interest_rate establecida en 0.02 (2%)
#     interest_rate = 0.02
    
#     def __init__(self, account_holder, balance):
#         # TODO: Inicializa las variables de instancia:
#         # - account_holder: el nombre del titular de la cuenta
#         # - balance: el saldo de la cuenta
#         self.account_holder = account_holder
#         self.balance = balance
    
#     def display_info(self):
#         # TODO: Muestra la información de la cuenta exactamente con este formato:
#         # "Account: [account_holder]"
#         # "Balance: $[balance]"
#         # "Interest Rate: [interest_rate]%"
#         # No olvides multiplicar interest_rate por 100 para mostrarlo como porcentaje
#         # Añade una línea en blanco después de la información
#         print(f"Account: {self.account_holder}")
#         print(f"Balance: ${self.balance}")
#         print(f"Interest Rate: {self.interest_rate*100}%")