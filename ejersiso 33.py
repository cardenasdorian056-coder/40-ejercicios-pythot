def pedir_kilometros():
    k=int(input("digite la distancia en kilometros"))
    return k
def hacer_calculo(k):
    millas = k * 0.621371
    return millas
def mostrar_mensaje(millas):
    print("la distancia en millas es " + str(millas))
#codigo principal
k=pedir_kilometros()
millas=hacer_calculo()
mostrar_mensaje(millas)