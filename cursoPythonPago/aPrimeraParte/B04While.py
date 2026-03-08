"""x=0
while x < 10:
    print(f"El numero es {x}")
    x+=1"""

"""bandera=True
contador=0
while bandera==True:
    print(f"hola mundo {contador}")
    contador+=1
    if contador == 10:
        bandera=False"""

"""num=0
while num!=3:
    a=0
    b=0
    print("1. Suma de dos numeros")
    print("2. Resta de dos numeros")
    print("3. Salir")
    num=int(input("Ingresa una opcion: "))
    if num==1 or num==2 or num==3:
        if num==1:
            a=float(input("Ingresa un numero: "))
            b=float(input("Ingresa otro numero: "))
            suma=a+b
            print(f"El resultado de la suma es {suma}")
        elif num==2:
            a=float(input("Ingresa un numero: "))
            b=float(input("Ingresa otro numero: "))
            resta=a-b
            print(f"El resultado de la suma es {resta}")
        else:
            print("Hasta luego")
            num=3
    else:
        print("Opcion invalida. Pulsa 1, 2 o 3")"""

"""bandera=True
while bandera==True:
    a=0
    b=0
    print("1. Suma de dos numeros")
    print("2. Resta de dos numeros")
    print("3. Salir")
    num=int(input("Ingresa una opcion: "))
    if num==1 or num==2 or num==3:
        if num==1:
            a=float(input("Ingresa un numero: "))
            b=float(input("Ingresa otro numero: "))
            suma=a+b
            print(f"El resultado de la suma es {suma}")
        elif num==2:
            a=float(input("Ingresa un numero: "))
            b=float(input("Ingresa otro numero: "))
            resta=a-b
            print(f"El resultado de la suma es {resta}")
        else:
            print("Hasta luego")
            bandera=False
    else:
        print("Opcion invalida. Pulsa 1, 2 o 3")"""

#si acierta el fallo, se realiza el programa
num = 10
bandera = True

while bandera == True:
    n = int(input("Dame un número del 1 al 20: "))
    if n > 0 and n < 20:
        if n == num:
            print("¡Adivinaste el número! Felicidades")
            bandera = False
        elif n > num:
            print(f"El número {n} es mayor, introduce uno menor")
        elif n < num:
            print(f"El número es menor que la meta, pon un número mayor")
    else:
        print("El número tiene que ser entre 1 a 20\n")
