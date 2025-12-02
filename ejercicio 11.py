def pedir_kilometros():
    k=int(input("digite cuantos kilometros va a pasar a millas "))
    return k
def hacer_calculo(k):
    t= 0.621371 * k
    return t
def mostra_resultado(t):
    print("sus kilometros en millas son " + str(t))

#codigoprincipal
k=pedir_kilometros()
t=hacer_calculo(k)
mostra_resultado(t)