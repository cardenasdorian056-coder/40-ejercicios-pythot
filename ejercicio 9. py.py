def pedir_basea():
    a = int(input("digite el largo de la base a"))
    return a
def pedir_baseb():
    b = int(input("digite el largo de la base b "))
    return b
def pedir_altura():
    h=int(input("digite la altura del trapecio "))
    return h
def hacer_calculo(a,b,h):
    t= ((a + b)* h)/2
    return t
def mostrar_resultado(t):
    print("el area del trapecio es " + str(t))

#codigo principal
a = pedir_basea()
b=pedir_baseb()
h=pedir_altura()
t=hacer_calculo(a,b,h)
mostrar_resultado(t)