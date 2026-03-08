print ("Bienvenido al calculo de la raiz cuadrada de un numero!! :) ")

numero=int(input("Introduce el numero del cual quieres saber la raiz cuadrada"))

intentos=0

while numero<0:
	print("no se puede hallar la raiz cuadrada de un numero negativo.")

	if intentos==2:
		print("has realizado el numero máximo de intentos, chao!! :( )")
		break;
	
	numero=int(input("Introduce el numero del cual quieres saber la raiz cuadrada"))
	
	if numero<0:
		intentos=intentos+1
if numero>0:
	solucion=math.sqrt(numero)
	print("La raiz cuadrada de: " + numero + " es: " solucion)

