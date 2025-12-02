def pedir_base():
    b=int(input("digite la base del triangulo"))
    return b
def pedir_altura():
    h=int(input("digite la altura del triangulo"))
    return h
def calcular_area(b , h):
    a= (b*h)/2
    return a
def mostrar_resultado(a):
    print("el area del triangulo es "+ str(a))

#codigo principal
b=pedir_base()
h=pedir_altura()
a=calcular_area(b , h)
mostrar_resultado(a)
