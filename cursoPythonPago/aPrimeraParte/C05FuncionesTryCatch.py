#ZeroDivisionError
def division(a,b):
    try:
        r=a/b
        print(f"La division es: {r}")
    except ZeroDivisionError:
        print("No se puede dividir entre 0")

    print("Continuar con el sistema")

res=division(5,0)
print(res)

#TypeError
def sumaDos(a,b):
    try:
        suma=a+b
        print(f"La suma es: {suma}")
    except TypeError:
        print("Uno de los valores no es un numero")
    print("Continuar con el sistema")

demo=sumaDos(5,"javier")

#ValueError
def sumaD():
    try:
        a=int(input("Ingresa un numero: "))
        b=int(input("Ingresa otro numero: "))
    except TypeError:
        print("Uno de los valores no es un numero")
    except ValueError:
        print("El valor es un string")
    else:
        suma=a+b
        print(f"La suma es: {suma}")

demo2=sumaD()

#continue
def sumaD():
    bandera=True
    while bandera==True:
        try:
            a=int(input("Ingresa un numero: "))
            b=int(input("Ingresa otro numero: "))
        except TypeError:
            print("Uno de los valores no es un numero")
            continue
        except ValueError:
            print("El valor es un string")
            continue
        else:
            suma=a+b
            print(f"La suma es: {suma}")
            bandera=False
    print("Continuar con el sistema")

demo2=sumaD()

#validar si un numero es entero
def pedirInt():
    bandera=True
    while bandera==True:
        try:
            a=int(input("Ingresa un numero entero: "))
            bandera=False
            return a
        except TypeError:
            print("Existe un error al cargar el dato")
            bandera=True

a=pedirInt()
b=pedirInt()
suma=a+b
print(f"La suma es: {suma}")


