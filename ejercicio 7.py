def pedir_gradoscelsius():
    c = float(input("digite los grados centigrados "))
    return c
def hacer_calculo(c):
    f = (c * (9/5)) + 32
    return f
def mostar_resultados(c , f):
    print(str(c) +" grados celsios en grados  farenger son "+ str(f))

#codigoprincipal
c= pedir_gradoscelsius()
f= hacer_calculo(c)
mostar_resultados(c , f)