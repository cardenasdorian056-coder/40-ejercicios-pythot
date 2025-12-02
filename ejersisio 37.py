def pedir_a():
    a=int(input("digite el valor que se desea saber si es multiplo"))
    return a
def pedir_b():
    b=int(input("digite si es multiplo de :"))
    return b
def hacer_calculo(a , b):
    multiplo= a % b
    return multiplo
def prosesar_resultado(multiplo):
    if multiplo == 0 :
        mensaje=" es multiplo "
    else :
        mensaje= " no es multiplo "
    return mensaje
def mostrar_mensaje(mensaje ,a , b):
    print("el  numero " + str(a) +mensaje +str(b))

#codigo principal
a=pedir_a()
b=pedir_b()
multiplo=hacer_calculo(a , b)
mensaje=prosesar_resultado(multiplo)
mostrar_mensaje(mensaje , a , b)