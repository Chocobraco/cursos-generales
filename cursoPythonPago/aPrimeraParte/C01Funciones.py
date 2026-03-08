def saludo():
    print("Hola")
saludo()

def saludar(nom, ap, edad):
    print(f"Hola {nom} {ap} tú tienes {edad} años")

"""saludar(input("Ingresa tu nombre: "),
        input("Ingresa tu apellido: "),
        int(input("Ingresa tu edad: ")))"""

def sumar():
    num1=float(input("Ingresa el primer numero: "))
    num2=float(input("Ingresa el segundo numero: "))
    if(num1>0 and num2>0):
        suma=num1+num2
        return suma
    else:
        print("Introduce numeros positivos")

"""resultado=sumar()
resultado+=10
print(f"El resultado es {resultado}")"""

def suma2(a,b):
    suma=a+b
    return suma

def pedirNumeros():
    v1=float(input("Ingresa el primer valor: "))
    v2=float(input("Ingresa el segundo valor: "))
    return v1,v2

"""x1,x2=pedirNumeros()
resultado=suma2(x1,x2)
print(f"El resultado es {resultado}")"""

#funcion predefinida: divmod: devuelve tupla con el cociente y el resto
def division(a,b):
    return divmod(a,b)

operacion=division(2,3)
print(f"El resultado es {operacion}")
#devuelve 0 (cociente) y 2 (resto)






