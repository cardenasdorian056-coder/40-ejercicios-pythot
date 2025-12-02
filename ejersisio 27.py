def pedir_a():
    a=int(input("digite un numero"))
    return a
def hacer_calculo(a  ):
    total= a ** 0.5
    return total
def mostrar_mensaje(total):
    print("la raiz cuadrada  del numeros es " + str(total))

#codigo principal
a=pedir_a()
total=hacer_calculo(a )
mostrar_mensaje(total)