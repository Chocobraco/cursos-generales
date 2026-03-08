# 22.- Para tributar un determinado impuesto se debe ser mayor de 16 años
#      y tener unos ingresos iguales o superiores a 10000 pesos mensuales.
#      Escribir un programa que pregunte al usuario su edad y sus ingresos mensuales
#      y muestre por pantalla si el usuario tiene que tributar o no.

edad=int(input("Ingresa tu edad: "))
ingreso=int(input("Ingresa tus ingresos: "))

if( 0 < edad < 100 and 0 < ingreso):
    if edad > 16 and ingreso >= 10000:
        print(f"Debes de pagar impuestos")
    else:
        print(f"Estas exento de pagar impuestos")
else:
    print(f"Tanto tu edad como tus ingresos han de ser mayores que 0")