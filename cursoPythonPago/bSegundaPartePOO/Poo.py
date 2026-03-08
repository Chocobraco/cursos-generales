#Instanciar: crear un objeto de una clase
print(f"\nInstancias")
class Coche:
    marca=""
    modelo=""
    motor=0.0

"""fm=Coche()
fm.marca=input("Ingrese el marca del coche: ")
fm.modelo=input("Ingrese el modelo del coche: ")
fm.motor=input("Ingrese el motor del coche: ")
print(f"La marca es: {fm.marca}, el modelo es: {fm.modelo}, y el motor es: {fm.motor}")"""

#Constructor
print(f"\nConstructor")
class Ropa:
    def __init__(self):
        self.marca="Pull&Bear"
        self.talla="M"
        self.color="Rojo"
r1=Ropa()
print(f"Marca: {r1.marca}")
print(f"Talla: {r1.talla}")
print(f"Color: {r1.color}")

#Operaciones
print(f"\nConstructor Operaciones")
class Operaciones:
    def __init__(self,a,b):
        self.suma=a+b
        self.resta=a-b
        self.mult=a*b
        self.div=a/b
    def resSuma(self):
        print(f"La suma es: {self.suma}")
    def resMult(self):
        print(f"La multiplicacion es: {self.mult}")
op1=Operaciones(1,2)
print(f"Suma: {op1.suma}. Y el resultado: {op1.resSuma()}")
print(f"Resta: {op1.resta}")
print(f"Mult: {op1.mult}")
print(f"Div: {op1.div}")

print(f"\nConstructor Operaciones2")
class Persona:
    def __init__(self, nom, edad, tel):
        self.nombre = nom
        self.edad = edad
        self.telefono = tel

    def Imprimir(self):
        print(f"Bienvenido {self.nombre} tiene {self.edad} y tu telefono es: {self.telefono}")

    def Comentario(self, texto):
        print(f"La Persona {self.nombre} nos dice {self.texto}")

    def Votar(self):
        if self.edad > 0:
            if self.edad >= 18:
                print("Eres mayor de Edad")
            else:
                print("No eres mayor de edad")
        else:
            print("Edad no valida")

p1 = Persona("Juan", 34, 5345435)
p1.Imprimir()
p1.Comentario("Nos Saluda desde España")
p1.Votar()

