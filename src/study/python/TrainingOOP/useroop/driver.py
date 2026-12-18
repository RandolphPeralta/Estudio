# TODO: Importa la clase User del módulo user
from user import User
# TODO: Obtén el caso de prueba de la entrada
test_case = input()

if test_case == "constructor_test":
    # TODO: Crea un objeto User con la contraseña inicial "secure123"
    user = User("secure123")
    print("User created successfully")
    print("Initial password set")

elif test_case == "correct_password_test":
    # TODO: Crea un objeto User con la contraseña inicial "secure123"
    user = User("secure123")
    # TODO: Prueba el método check_password con la contraseña correcta
    #       Imprime "Password check successful!" si devuelve True
    #       Imprime "Password check failed!" si devuelve False
    result = user.check_password("secure123")
    if result:
        print("Password check successful!")
    else:
        print("Password check failed!")

elif test_case == "incorrect_password_test":
    # TODO: Crea un objeto User con la contraseña inicial "secure123"
    user = User("secure123")
    # TODO: Prueba el método check_password con la contraseña incorrecta "wrong"
    #       Imprime "Incorrect password rejected!" si devuelve False
    #       Imprime "Security issue: incorrect password accepted!" si devuelve True
    result = user.check_password("wrong")
    if not result:
        print("Incorrect password rejected!")
    else:
        print("Security issue: incorrect password accepted!")

elif test_case == "change_password_test":
    # TODO: Crea un objeto User con la contraseña inicial "secure123"
    user = User("secure123")
    # TODO: Prueba a cambiar la contraseña de "secure123" a "newpass456"
    #       Imprime "Password changed successfully!" si devuelve True
    #       Imprime "Password change failed!" si devuelve False
    result = user.change_password("secure123", "newpass456")
    if result:
        print("Password changed successfully!")
    else:
        print("Password change failed!")
    
    # TODO: Verifica que la nueva contraseña funcione comprobando "newpass456"
    #       Imprime "New password works!" si devuelve True
    #       Imprime "New password doesn't work!" si devuelve False
    if user.check_password("newpass456"):
        print("New password works!")
    else:
        print("New password doesn't work!")

elif test_case == "change_password_wrong_old_test":
    # TODO: Crea un objeto User con la contraseña inicial "secure123"
    user = User("secure123")
    # TODO: Intenta cambiar la contraseña con una contraseña anterior incorrecta
    #       Imprime "Security working: incorrect old password rejected!" si devuelve False
    #       Imprime "Security issue: password changed with wrong old password!" si devuelve True
    result = user.change_password("wrong", "hackerpw")
    if not result:
        print("Security working: incorrect old password rejected!")
    else:
        print("Security issue: password changed with wrong old password!")

elif test_case == "comprehensive_test":
    # TODO: Crea un objeto User con la contraseña inicial "secure123"
    user = User("secure123")
    print("User created with initial password")
    
    # TODO: Prueba el método check_password con la contraseña correcta
    if user.check_password("secure123"):
        print("Initial password verification successful")
    
    # TODO: Prueba el método check_password con una contraseña incorrecta
    if not user.check_password("wrongpass"):
        print("Incorrect password properly rejected")
    
    # TODO: Prueba a cambiar la contraseña de "secure123" a "newpass456"
    if user.change_password("secure123", "newpass456"):
        print("Password successfully changed")
    
    # TODO: Verifica que la contraseña anterior ya no funcione
    if not user.check_password("secure123"):
        print("Old password no longer works")
    
    # TODO: Verifica que la nueva contraseña funcione
    if user.check_password("newpass456"):
        print("New password works correctly")
    
    # TODO: Intenta cambiar la contraseña con una contraseña anterior incorrecta
    if not user.change_password("wrongold", "hackerpw"):
        print("Security maintained: wrong old password rejected")
    
    # TODO: Verifica que la contraseña siga siendo segura después de un intento fallido de cambio
    if user.check_password("newpass456"):
        print("Password remains secure after failed change attempt")

else:
    print("Unknown test case")