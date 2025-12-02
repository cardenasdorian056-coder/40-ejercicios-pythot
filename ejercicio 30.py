def pedir_radio():
    r=int(input("digite un radio de un circulo"))
    return r
def calcular_circuferencia(r):
    c = 2* 3.1416 * r
    return c
def mostrar_mensaje(c):
    print("la circuferencia del circulo es " + str(c))

#codigoprincipal
r=pedir_radio()
c=calcular_circuferencia(r)
mostrar_mensaje(c)
