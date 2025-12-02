def pedir_radio():
    r= int(input("digite el radio de la base del cono "))
    return r
def pedir_altura():
    h = int(input("digite la altura del cono "))
    return h
def hacer_calculo(r , h ):
    v = (1/3) * 3.1416  * (r^2) * h
    return v
def mostrar_resultado(v):
    print(" el area del cono es " + str(v))

#codigoprincipAL
r= pedir_radio()
h = pedir_altura()
v = hacer_calculo(r , h)
mostrar_resultado(v)
