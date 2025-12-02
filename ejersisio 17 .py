def pedir_libras():
    l=int(input("digite las libreas a tranformar"))
    return l
def hacer_calculo(l):
    k=l * 0.5
    return k
def mostrar_mensaje(k):
    print("en kilogramos serian " + str(k))

#codigo principal
l=pedir_libras()
k=hacer_calculo(l)
mostrar_mensaje(k)