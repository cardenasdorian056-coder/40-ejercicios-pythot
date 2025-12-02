def  pedir_litros():
    l=float(input("digite la cantidad de litrros que posee"))
    return l
def hacer_proseso(l):
    g= l * 0.264172
    return g
def mostrar_mensaje(g):
    print("los litros transformados a galones son" + str(g))

#codigo principal
l=pedir_litros()
g=hacer_proseso(l)
mostrar_mensaje(g)