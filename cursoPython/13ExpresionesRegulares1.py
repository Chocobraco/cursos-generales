import re

cadena="Vamos a aprender expresiones regulares en Python. Python es un lenguaje de sintaxis sencilla"

'''#el primer parametro será lo que queremos encontrar y el segundo donde lo queremos encontrar
print(re.search("aprender", cadena))'''

textoBuscar=input("introduce el texto ha buscar: ")

'''if re.search(textoBuscar, cadena) is not None:
	print("he encontrado lo que buscas")
else: 
	print("no existe")'''

textoEncontrado=re.search(textoBuscar, cadena)

print(textoEncontrado.start())
print(textoEncontrado.end())
print(textoEncontrado.span())

print(re.findall(textoBuscar, cadena))
print(len(re.findall(textoBuscar, cadena)))

