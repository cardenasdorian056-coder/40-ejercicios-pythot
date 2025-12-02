def pedir_hancho():
    h = int(input("digite el ancho del rectangulo"))
    return h
def pedir_largo():
    l = int(input("digite el largo rectangulo"))
    return l
def hacer_calculo(h , l):
    a = h * l
    return a
def mostrar_resultado(a):
    print("el area del rectangulo es " + str(a))

#codigo principal
h = pedir_hancho()
l = pedir_largo()
a = hacer_calculo(h , l )
mostrar_resultado(a)