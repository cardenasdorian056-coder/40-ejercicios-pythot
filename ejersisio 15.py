def pedir_base():
    b =int(input("digite la base del paralelograma"))
    return b
def pedir_altura():
    h=int(input("digite la altura del paralelograma"))
    return h
def realizar_calculo(b , h):
    a = b * h
    return a
def mostrar_mensaje(a):
    print("el area del paralelograma es " + str(a))


#codigoprincipal
b=pedir_base()
h=pedir_altura()
a=realizar_calculo(b , h)
mostrar_mensaje(a)