def pedir_base():
    piso =int(input("DIGITE LA BASE DEL TRANGULO"))
    return piso
def pedir_altura():
    altura = int(input("DIGITE  LA ALTURA DEL TRIANGULO"))
    return altura
def hacer_calculo(piso , altura):
    area = (piso * altura)/2
    return area

def mostrar_resultado(area):
    print ("el area del triangulo es:"+ str(area))

#codigo principal
piso = pedir_base()
altura = pedir_altura()
area = hacer_calculo(piso , altura)
mostrar_resultado(area)