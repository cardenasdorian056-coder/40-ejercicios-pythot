def pedri_a():
    a=int(input("digite el valor a"))
    return a
def pedir_b():
    b=int(input("digite el valor b"))
    return b
def prosesar_numero(a , b):
    cociente=a /b 
    return cociente
def mostrar_mensaje(cociente):
    print("el cociente entre los dos numeros es " + str(cociente))

#codigo principal
a=pedri_a()
b=pedir_b()
cociente=prosesar_numero(a ,b)
mostrar_mensaje(cociente)