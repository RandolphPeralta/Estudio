class User:
    def __init__(self, password):
        # TODO: Guarda la contraseña como un atributo privado usando un guion bajo doble (__)
        #       Esto dificulta el acceso desde fuera de la clase
        self.__password = password
    
    def check_password(self, input_password)-> bool:
        # TODO: Devuelve True si input_password coincide con la contraseña privada almacenada
        #       De lo contrario, devuelve False
        return self.__password == input_password
    
    def change_password(self, old_password, new_password):
        # TODO: Comprueba si old_password es correcta usando el método check_password
        # TODO: Si old_password es correcta, actualiza la contraseña privada a new_password y devuelve True
        # TODO: Si old_password es incorrecta, devuelve False sin cambiar la contraseña
        if self.change_password(old_password):
            self.__password = new_password
            return True
        else:
            return False