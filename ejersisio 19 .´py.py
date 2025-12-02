def pedir_base():
    b=int(input("digite la longitud de la base"))
    return b
def pedir_altura():
    h=int(input("digite la longitud de la base"))
    return h
def pedir_ancho():
    c=int(input("digite el ancho del prisma triangular"))
    return c
def prosesar_datos(b , h , c):
    v=(b * c / 2) * h
    return v
def mostrar_mensaje(v):
    print("el volumen del prisma triangular seria" + str(v))

#codigoprincipoal
b=pedir_base()
h=pedir_altura()
c=pedir_ancho()
v=prosesar_datos(b , h , c)
mostrar_mensaje(v)