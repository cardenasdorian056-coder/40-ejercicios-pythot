def pedir_cantidad():
    d = float(input("digite la cantidad a a pasar "))
    return d
def pedir_tasacambio():
    t =float(input("digite la tasa de cambio "))
    return t
def hacer_calculo(d,t):
    v = t * d
    return v
def mostrar_resultados(v):
    print("la cantidad  total hecho el cambio es " + str(v))

#codigoprincipal
d= pedir_cantidad()
t= pedir_tasacambio()
v= hacer_calculo(d,t)
mostrar_resultados(v)