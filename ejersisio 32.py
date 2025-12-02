def pedir_largo():
    l=int(input("digite el lar del rectangulo"))
    return l
def pedir_ancho():
    c=int(input("digite el ancho del rectangulo"))
    return c
def hacer_calculo(l , c):
    a= l*c
    return a
def mostrar_mensaje(a):
    print("el area del rectangulo es"+ str(a))

#codigo principal
l=pedir_largo()
c=pedir_ancho()
a=hacer_calculo(l , c)
mostrar_mensaje(a)
