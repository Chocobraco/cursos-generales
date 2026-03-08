numero=int(input("Ingresa un numero: "))

if(numero > 0):
    if(numero % 2 == 0):
        print(f"El numero {numero} es par.")
    else:
        print(f"El numero {numero} es impar.")
else:
    print("El numero ha de ser mayor que 0.")