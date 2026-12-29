from abc import ABC, abstractmethod

class IPaycard(ABC):
    
    @abstractmethod
    def pay(self):
        pass

class CreditCard(IPaycard):
    def pay(self, amount):
        return f"Paid ${amount} with Credit Card"

class PayPal(IPaycard):
    def pay(self, amount):
        return f"Paid ${amount} with PayPal"

class Bitcoin(IPaycard):
    def pay(self, amount):
        return f"Paid ${amount} with Bitcoin"

class ShoppingCart:
    def __init__(self):
        self.total = 0
        self.payment_strategy = None
    
    def add_item(self, price):
        self.total += price
    
    def set_payment_strategy(self, strategy):
        self.payment_strategy = strategy
    
    def checkout(self):
        return self.payment_strategy.pay(self.total)

cart = ShoppingCart()
cart.add_item(50)
cart.add_item(30)

# Usa la estrategia de tarjeta de crédito
cart.set_payment_strategy(CreditCard())
print(cart.checkout())

# Cambia a la estrategia de PayPal
cart.set_payment_strategy(PayPal())
print(cart.checkout())