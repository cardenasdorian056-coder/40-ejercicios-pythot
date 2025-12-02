def pedir_a():
    a=int(input("digite un valor a"))
    return a
def pedir_b():
    b=int(input("digite un balor b"))
    return b
def hacer_calculo(a ,  b):
    total= a / b
    return total
def mostrar_mensaje(total):
    print("la divicion de los numeros es " + str(total))

#codigo principal
a=pedir_a()
b=pedir_b()
total=hacer_calculo(a , b)
mostrar_mensaje(total)