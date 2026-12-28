class DatabaseConnection:
    # TODO: Crea una variable de clase privada _instance inicializada a None
    # Esto almacenará la instancia única
    _instance = None
    
    def __new__(cls):
        # TODO: Implementa el método __new__ para garantizar que solo se cree una instancia
        # TODO: Comprueba si cls._instance es None
        # TODO: Si es None, crea una nueva instancia usando super().__new__(cls)
        # TODO: Devuelve cls._instance
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        # TODO: Solo la primera vez (si no hasattr(self, "host")):
        # TODO: Inicializa la variable de instancia 'host' a "localhost"
        # TODO: Inicializa la variable de instancia 'connected' a False
        if not hasattr(self, "host"):
            self.host = "localhost"
            self.connected = False
    
    def connect(self):
        # TODO: Establece el atributo 'connected' en True
        # TODO: Imprime "Connected to database at localhost"
        self.connected = True
        print("Connected to database at localhost")
    
    def disconnect(self):
        # TODO: Establece el atributo 'connected' en False
        # TODO: Imprime "Disconnected from database"
        self.connected = False
        print("Disconnected from database")

test_case = input()

if test_case == "identity_check":
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    print(db1 is db2)  # Debería imprimir True

#-----------------------
# # Sin patrón - crea múltiples instancias
# class DatabaseConnection:
#     def __init__(self):
#         self.connection = "Connected to database"

# # Con el patrón Singleton - garantiza una única instancia
# class DatabaseConnection:
#     _instance = None
    
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls)
#             cls._instance.connection = "Connected to database"
#         return cls._instance