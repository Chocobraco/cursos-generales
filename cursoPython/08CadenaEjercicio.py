email=input("introduce su correo electronico por favor: ")

print("Usted ha introducido: ", email)

arroba=email.count('@') #email.count cuenta cuántas veces aparece @

if(arroba!=1 or email.rfind('@')==(len(email)-1) or email.find('@')==0 ):
	#arroba!=1: si no hay exactamente una arroba
	#email.rfind: busca la posicion de @
	#len(email)-1: calcula la longitud de la cadena. Al restar -1 obtenemos el idnicide del ultimo caracter
	#email.fin('@')==0: verifica si el primer caracter es @
	print("mail incorrecto")
else:
	print("mail correcto")