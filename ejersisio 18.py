
def pedir_lado():
    l=int(input("digite el lado del hexagono regular"))
    return l
def hacer_calculo(l):
    reiz3 = 1.732
    a= (3 *reiz3 / 2)* (l **2)
    return a
def mostrar_mensaje(a):
    print("el area total del hexagono seria" + str(a))
#codigoprincipa
l=pedir_lado()
a=hacer_calculo(l)
mostrar_mensaje(a)