def pedir_a():
    a=int(input("digite el valor a"))
    return a
def pedir_b():
    b=int(input("digite el valor b"))
    return b
def prosesar_resultado(a , b):
    if a > b :
        mensaje=" el valor " +str(a) + " es mayor que " + str(b)
    else :
        mensaje= " el valor "+str(b) + " es mayor que " + str(a)
    return mensaje
def mostrar_mensaje(mensaje  ):
    print(mensaje)
#codigo principal
a=pedir_a()
b=pedir_b()
mensaje=prosesar_resultado(a , b)
mostrar_mensaje(mensaje)