# Sin patrón - crea múltiples instancias
class DatabaseConnection:
    def __init__(self):
        self.connection = "Connected to database"

# Con el patrón Singleton - garantiza una única instancia
class DatabaseConnection:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection = "Connected to database"
        return cls._instance