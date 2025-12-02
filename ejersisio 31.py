def pedir_hora():
    h=int(input("digite el numero de horas"))
    return h
def prosesar_datos(h):
    m=h *60
    return m
def mostrar_mensaje(m):
    print("la cantidad de horas en minutos es" + str(m))

#codigo principal
h=pedir_hora()
m=prosesar_datos(h)
mostrar_mensaje(m)