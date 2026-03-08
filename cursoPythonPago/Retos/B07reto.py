"""
23.- Un Restaurante hace descuentos en su Buffet con las siguientes reglas:
    Menores de 5 años no pagan.
    De 6 a 12 años pagan la mitad del buffet.
    De 12 a 15 años pagan la tercera parte.
    Mayores de 50 años pagan la mitad.
    Personas que cumplan años ese día no pagan buffet.
-> Hacer un programa que te diga cuánto es la cuenta.

"""
cuenta=float(input("Ingresa la cuenta del buffet: "))
personas=int(input("Introduce el numero de personas:"))
pago=0
cuentaFinal=0

if cuenta > 0 and personas > 0:
    for i in range(1, personas+1):
        print(f"Persona {i}")
        edad=int(input(f"Introduce la edad de la persona {i}:"))
        cum = input("¿hoy es tu cumple? Y=si -- N=no.")

        if cum.lower() == "y":
            print("Felicidades! Hoy no pagas.")
        if edad<5:
            print("No pagas por ser menor de 5")
        elif 6 < edad < 12:
            print("Pagas la mitad del buffet")
            pago = cuenta/2
        elif 13 < edad < 15:
            print("Pagas la tercera parte del buffet")
            pago = cuenta / 3
        elif edad > 50:
            print("Pagas la mitad del buffet")
            pago = cuenta / 2
        else:
            pago=cuenta
            print("Pagan el precio completo del buffet.")

        cuentaFinal+=pago

    print(f"\nTotal a pagar por todos los comensales: ${cuentaFinal:.2f}")

else:
    print("La cuenta y el número de personas deben ser mayores que 0.")

