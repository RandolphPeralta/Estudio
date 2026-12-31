class File:
    def __init__(self, name, size):
        self.name = name
        self.size = size
    
    def get_size(self):
        return self.size
    
    def display(self):
        return f"File: {self.name} ({self.size}KB)"

class Folder:
    def __init__(self, name):
        self.name = name
        self.children = []
    
    def add(self, item):
        self.children.append(item)
    
    def get_size(self):
        total = 0
        for child in self.children:
            total += child.get_size()
        return total
    
    def display(self):
        result = f"Folder: {self.name}"
        for child in self.children:
            # Aplica sangría a cada línea del elemento hijo
            text = child.display().replace("\n", "\n  ")
            result += f"\n  {text}"
        return result

# Crea archivos
file1 = File("document.txt", 10)
file2 = File("image.jpg", 50)

# Crea carpetas
documents = Folder("Documents")
root = Folder("Root")

# Construye la estructura de árbol
documents.add(file1)
root.add(documents)

# Utiliza de manera uniforme
print(f"Root size: {root.get_size()}KB")
print(root.display())

#----------------------------------

class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def get_price(self):
        return self.price
    
    def show(self):
        return f"{self.name}: ${self.price}"

class Menu:
    def __init__(self, name):
        self.name = name
        self.items = []
    
    def add(self, item):
        self.items.append(item)
    
    def get_price(self):
        total = 0
        for item in self.items:
            total += item.get_price()
        return total
    
    def show(self):
        result = f"{self.name} Menu:"
        for item in self.items:
            result += f"\n  {item.show()}"
        return result