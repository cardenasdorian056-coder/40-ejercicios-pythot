def pedrir_radio():
    r= int(input("digite el radio del circulo"))
    return r
def hacer_calculo(r):
    a = 3.1416 * (r^2)
    return a
def mostrar_resultados(a):
    print("el area del circulo es " + str(a))

#coidgo pricipal
r= pedrir_radio()
a = hacer_calculo(r)
mostrar_resultados(a)