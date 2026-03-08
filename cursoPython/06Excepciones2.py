import math

def calculaRaiz(num1):
	if num1<0:
		return ValueError("el numero no puede ser negativo")
	else:
		return math.sqrt(num1)

op1=(int(input("introduce un numero")))

try:

	print(calculaRaiz(op1))
except ValueError as ErrordeNumNegativo:
	print(ErrordeNumNegativo)
print("programa terminado")