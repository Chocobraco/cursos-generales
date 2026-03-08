from sympy.strategies.core import switch
# 18.- Escribir un programa que pregunte al usuario su edad y muestre por pantalla lo siguiente:
#    - si está entre 1 a 11     -> Niño
#    - si está entre los 12 a los 14 -> Adolescente
#    - si está entre los 15 a los 17 -> Joven
#    - si está entre los 18 a los 25 -> Joven - Adulto
#    - si está entre los 25 a los 35 -> Adulto
#    - si está entre los 36 a los 50 -> Señor
#    - si está entre los 51 a los 100 -> Adulto Mayor

edad = int(input("Ingrese su edad: "))

if (edad > 0 and edad < 100):
    print("Edad valida")
    if edad >= 1 and edad <= 11:
        print("Eres un Niño")
    elif edad >= 12 and edad <= 14:
        print("Eres un Adolescente")
    elif edad >= 14 and edad <= 17:
        print("Eres un Joven")
    elif edad >= 18 and edad <= 25:
        print("Eres un Joven - Adulto")
    elif edad >= 26 and edad <= 35:
        print("Eres un Adulto")
    elif edad >= 36 and edad <= 50:
        print("Eres un Señor")
    elif edad >= 51 and edad <= 100:
        print("Adulto Mayor")
    else:
        print("Edad fuera de rango")
else:
    print("Edad incorrecta. Ingresa una edad entre 0 y 100")
