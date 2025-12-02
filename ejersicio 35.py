def pedir_dinero():
    dinero=int(input("digite la cantidad de dinero que tiene en la cuenta"))
    return dinero
def hacer_calculo(dinero):
    interes=dinero *0.05
    return interes
def mostrar_mensaje(interes):
    print("el 5 porciento de interes de su cuenta es"+ str(interes))

#codigo principal
dinero=pedir_dinero()
interes=hacer_calculo(dinero)
mostrar_mensaje(dinero)