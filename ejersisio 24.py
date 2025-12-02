def pedir_a():
    a=int(input("digite un numero"))
    return a
def hacer_calculo(a  ):
    total= a * a
    return total
def mostrar_mensaje(total):
    print("el cuadrado del numeros es " + str(total))

#codigo principal
a=pedir_a()
total=hacer_calculo(a )
mostrar_mensaje(total)