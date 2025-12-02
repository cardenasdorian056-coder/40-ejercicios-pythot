def pedir_longitud():
    l =int(input("digite la longitud del prisma "))
    return l
def pedir_ancho():
    c=int(input("digite el ancho del prisma "))
    return c
def pedir_altura():
    h=int(input("digite la altura del prisma "))
    return h
def hacer_calculo(l,c,h):
    v=l*c*h
    return v
def mostrar_resultado(v):
    print("el volummen del prisma rectangular es " + str(v))

#codigoprincipal
l=pedir_longitud()
c=pedir_ancho()
h=pedir_altura()
v=hacer_calculo(l,c,h)
mostrar_resultado(v)