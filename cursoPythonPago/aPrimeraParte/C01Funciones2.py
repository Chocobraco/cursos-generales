#mayor n numeros
def mayorN(a,b,c,d):
    mayor=max(a,b,c,d)
    return mayor

r=mayorN(3,4,5,6)
print(f"El mayor es {r}")

#minimo n numeros
def minimoN(a,b,c,d):
    minimo=min(a,b,c,d)
    return minimo

r=minimoN(3,4,5,6)
print(f"El minimo es {r}")

#Menu completo
def sumaDos():
    n1=float(input("Ingresa un numero: "))
    n2=float(input("Ingresa otro numero: "))
    suma=n1+n2
    print(f"El resultado de la suma es {suma}")

def restaDos():
    n1=float(input("Ingresa un numero: "))
    n2=float(input("Ingresa otro numero: "))
    resta=n1-n2
    print(f"El resultado de la resta es {resta}")

def multiDos():
    n1=float(input("Ingresa un numero: "))
    n2=float(input("Ingresa otro numero: "))
    mul=n1*n2
    print(f"El resultado de la multiplicacion es {mul}")

#comienza menu
num=1
bandera=True
while bandera == True:
    print("1.-Suma de dos numeros: ")
    print("2.-Resta de dos numeros: ")
    print("3.-Multiplicacion de dos numeros: ")
    print("4.-Salir: ")
    num=int(input("Selecciona una opción: "))
    if num == 1 or num == 2 or num == 3:
        if(num == 1):
            sumaDos()
        elif(num == 2):
            restaDos()
        elif(num == 3):
            multiDos()
        else:
            print("Hasta la proxima. ")
            bandera=False
    else:
        print("No es una opcion valida. Pulsa 1, 2, 3 o 4")


