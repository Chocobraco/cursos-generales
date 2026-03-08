import re

lista_nombres=['Ana Gomez',
				'Maria Martin',
				'Sandra lopez',
				'Lorena Perdones',
				'http://pildorasinformaticas.es',
				'ftp://pildorasinformaticas.es',
				'http://pildorasinformaticas.com',
				'ftp://pildorasinformaticas.com',
				'http://informaticaEspaña.es',
				'ftp://informaticaEspaña.es',
				'http://informaticaEspaña.com',
				'pato'
				'niños',
				'niñas']

for elemento in lista_nombres:
	if re.findall('^Sandra', elemento):
		print (elemento)

	elif re.findall('Perdones$', elemento):
		print (elemento)

	elif re.findall('es$', elemento):
		print (elemento)

	elif re.findall('^ftp', elemento):
		print (elemento)

	elif re.findall('[ñ]', elemento):
		print (elemento)

	elif re.findall('niñ[oa]', elemento):
		print (elemento)