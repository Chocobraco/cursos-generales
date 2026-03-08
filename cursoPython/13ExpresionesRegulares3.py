import re

lista_nombres=['Ana',
				'Maria',
				'Sandra',
				'Lorena',
				'Pedro',
				'Juan',
				'Tote']
#nombres que tienen letras desde el rango o-t
for elemento in lista_nombres:
	if re.findall('[o-t]', elemento):
		print (elemento)

#nombres que empizan con mayusculas
for elemento in lista_nombres:
	if re.findall('^[O-T]', elemento):
		print (elemento)
