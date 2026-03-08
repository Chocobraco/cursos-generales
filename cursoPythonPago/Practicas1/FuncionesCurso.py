#importar todas mis funciones
import FuncionesGlobales2
import FuncionesGlobales2 as FG
from FuncionesGlobales2 import *
from FuncionesGlobales2 import raizCuadrada

print(f"El valor de pi es: {FuncionesGlobales2.pi}")

#area circulo
print(f"El area de un circulo con radio 5 es: {FuncionesGlobales2.areaCirculo(5)}")
ra=int(input("Dame el valor del radio del circulo: "))
AC=round(FuncionesGlobales2.areaCirculo(ra),2)
print(f"El valor del area del circulo con radio={ra} es: {AC}")

#area triangulo
print(f"El area de un triangulo de base=3 y altura=5 es: {FuncionesGlobales2.areaTriangulo(3,5)}")
bt=int(input("Dame el valor de la base del triangulo: "))
ht=int(input("Dame el valor de la altura del triangulo: "))
AT=round(FuncionesGlobales2.areaTriangulo(bt, ht),2)
print(f"El valor del area del triangulo con base={bt} y altura={ht} es: {AT}")

#raiz cuadrada
a=input("Dame un numero para calcular la raiz cuadrada: ")
re=round(raizCuadrada(a),2)
print(f"La raiz cuadrada de {a} es: {re}")