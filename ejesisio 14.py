def pedir_datos():
    pulgadas = float(input("digite la cantidad de pulgadas que va a comvertir a sentimetros"))
    return pulgadas
def prosesar_dato(pulgadas):
    total= pulgadas * 2.54
    return total
def mostrar_mensaje(total):
    print("la cantidad "+str(pulgadas)+ " que envio en centimetros es" + str(total))

#codigo principal
pulgadas=pedir_datos()
total=prosesar_dato(pulgadas)
mostrar_mensaje(total)