print("Verificacion de acceso")

nota_alumno=int(input("Introduce tu nota, por favor"))

if nota_alumno<5:
	print("Suspenso")
elif nota_alumno>=5:
	print("Aprobado")
else:
	print("Nota incorrecta")