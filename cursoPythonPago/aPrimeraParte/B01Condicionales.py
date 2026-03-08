#igualdad a == b
#asignar valor a = b
#diferencia a != b --> a=5 , b=4 TRUE
#menor que a < b --> a=3 , b=6 TRUE
#menor o igual a <= b --> a=3 , b=3 TRUE
#mayor que a > b
#mayor o igal que a >= b

a=5
b=10

if a > b:
    print("A es Mayor")
    print(str(a) + " > " + str(b))

elif a < b:
    print("B es Mayor")
    print(str(b) + " > " + str(a))

elif a == b:
    print("A es igual B")
    print(str(a) + " = " + str(b))

elif a != b:
    print("A es Diferente B")
    print(str(a) + " != " + str(b))

else:
    print("No es una opción condicionada")
