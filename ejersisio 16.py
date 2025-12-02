def pedir_lado():
    l=int(input("digites un lado del cubo "))
    return l
def hacer_calculo(l):
    v=l * l * l
    return v
def mostrar_mensaje(v):
    print("el volumen del cubo seria" +str(v))

#codigoprincipal
l=pedir_lado()
v=hacer_calculo(l)
mostrar_mensaje(v)
