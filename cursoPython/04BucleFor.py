email=input("Introduce tu eamil: ")

correo=False
contadorArroba=0
contadorPunto=0

contrasegna=input("Introduce tu contraseña: ")

for i in range(len(email)):
	if email[i]=="@":
		contadorArroba=contadorArroba+1

	if email[i]==".":
		contadorPunto=1

if contadorPunto!=1 and contadorArroba>=1:
	correo=True
	print("Email correcto")
else: 
	print("Email incorrecto")

if correo==True:
	for i in range(len(contrasegna)):
		if contrasegna[i]<8 and " ":
			print("contraseña errónea")
		else:
			print("Contraseña OK") 
