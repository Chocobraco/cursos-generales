/*nombreUsuario=input("Introduce tu nombre de Usuario: ")

print ("El nombre es: ", nombreUsuario.upper())

print ("El nombre es: ", nombreUsuario.lower())

print ("El nombre es: ", nombreUsuario.capitalize())*/

edad=input("Introduce la edad del usuario: ")

print(edad.isdigit()) #devuelve TRUE o FALSE en funcion de si introducimos una letra o digito

while(edad.isdigit()==False):
	print("Por favor, Introduce un valor numérico")
	edad=input("Introduce la edad: ")

if (int(edad)<18):
	print("No puede pasar")
else:
	print("Puede pasar")