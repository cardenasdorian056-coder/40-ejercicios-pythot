def pedir_radio():
    r = int(input("digite el radio de la base del cilindro"))
    return r
def pedir_altura():
    h = int(input("digitel la altura del cilindro"))
    return h
def hacer_calculo( r , h):
    r = r^2
    volumen= 3.1416 * r * h
    return volumen
def mostrar_resultados(volumen):
    print("el volumen del cilindro es " + str(volumen) )
#codigo principal
r = pedir_radio()
h = pedir_altura()
volumen = hacer_calculo(r , h)
mostrar_resultados(volumen)