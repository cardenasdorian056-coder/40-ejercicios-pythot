def pedir_a():
    a=int(input("digite el valor a :"))
    return a
def pedir_b():
    b=int(input("digite el valor b :"))
    return b
def calcular_promedio(a , b):
    promedio=(a + b)/2
    return promedio
def mostrar_mensaje(promedio):
    print("el promedio entre lo dos numeros que ingreso es "+str(promedio))

#codigo principal
a=pedir_a()
b=pedir_b()
promedio=calcular_promedio(a , b)
mostrar_mensaje(promedio)