def pedir_a():
    a=int(input("digite  valor "))
    return a
def hacer_calculo(a ):
    total= a % 2
    return total
def validar_dato(total):
    if total > 0 :
        mensaje = "impar"
    else:
        mensaje= " par"
    return mensaje
def mostrar_mensaje(mensaje):
    print("el residuo de los numeros es " + mensaje)

#codigo principal
a=pedir_a()
total=hacer_calculo(a)
mensaje = validar_dato(total)
mostrar_mensaje(mensaje)