def pedir_radio():
    radio = float(input("digite el radio de la esfera en cm "))
    return radio
def hacer_calculo(radio):
    radio = radio * radio * radio
    volumen = (3/4)*3.1416*radio
    return volumen
def mostrar_resultado(volumen):
    print("el volumen del triangulo es " + str(volumen) )

#codigoprincipal 
radio = pedir_radio()
volumen = hacer_calculo(radio)
mostrar_resultado(volumen)
