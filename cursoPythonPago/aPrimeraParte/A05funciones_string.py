#CAPITALIZE: Pone la primera letra en mayuscula
dir="demo de la direccion uno"
print("Capitalize: " + dir.capitalize())
print("-----------------")
#CASEFOLD: pone las primeras letras en minuscula
nom="Javier Galan Alba"
print("Casefold: " + nom.casefold())

#CENTER:
dato="Ferrary"
dato=dato.center(30)
print("Center: " + dato)
print("-----------------")

#COUNT: cuenta número de veces que se repite un elemento
dat="las manzanas son rojas. Las manzanas son una fruta. La manzana es guay"
print("Count: " + str(dat.count("manzana", 0, 13)))
print("-----------------")

#ENDWITH: la cadena termina con lo que diga?
da="hola, bienvenido al mundo de python"
rd=da.endswith("de python")
print("endswith: " + str(rd))
print("-----------------")

#FIND: buscar contenido
rd=dat.find("rojas")
print("find: " + str(rd))
print("-----------------")

#FORMAT: dar formato a nuestra salida
text1="mi nombre es {nombre} mi edad {edad}".format(nombre="javier", edad=27)
text2="mi nombre es {0} mi edad {1}".format("javier", 27)
text3="mi nombre es {} mi edad {} y mi tlf {}".format("javier", 27, 666)
print("format: " + str(text1))
print("format: " + str(text2))
print("format: " + str(text3))
print("-----------------")

#ISALNUM: si un caracter es alfanumerico
dato="javier12"
dat="javier1?2"
rd=dato.isalnum()
rt=dat.isalnum()
print("isalnum es caracter: " + str(rd))
print("isalnum NO es caracter: " + str(rt))
print("-----------------")

#ISALPHA: si un caracter está en el alfabeto (a-z)
dato="javier"
dat="javier12"
rd=dato.isalpha()
rt=dat.isalpha()
print("isalnum esta en alfabeto: " + str(rd))
print("isalnum NO esta en alfabeto: " + str(rt))
print("-----------------")

#ISLOWER: para validar si el texto está en minuscula
dato="javier"
dat="Javier12"
rd=dato.islower()
rt=dat.islower()
print("isalnum esta en minuscula: " + str(rd))
print("isalnum NO esta en minuscula: " + str(rt))
print("-----------------")

#ISNUMERIC: validar si algun dato es numerico
dato="javier"
dat="12"
rd=dato.isnumeric()
rt=dat.isnumeric()
print("isalnum es numerico: " + str(rd))
print("isalnum NO es numerico: " + str(rt))
print("-----------------")

#ISUPPER: para validar si es mayuscula
dato="javier"
dat="JAVIER"
rd=dato.isupper()
rt=dat.isupper()
print("isalnum esta en mayuscula: " + str(rt))
print("isalnum NO esta en mayuscula: " + str(rd))
print("-----------------")

#JOIN
dato=("javier", "juan", "sergio", "aurora")
rd="#".join(dato)
print("Join: " + str(rd))
print("-----------------")

#LOWER: pasar to a minuscula
dat="BIENVENIDO"
print("lower: " + str(dat.lower()))
print("-----------------")

#UPPER: pasar to a mayuscula
dat="bienvenido"
print("upper: " + str(dat.upper()))
print("-----------------")

#LSTRIP: quita el espacio del lado izquierdo
dato="            Melon     cocido"
rd=dato.lstrip()
print("lstrip: " + str(rd))
print("-----------------")

#MAKETRANS, TRANSLATE (cambio lo que quiero por lo que quiero)
dato="Hola Javier123"
rd=dato.maketrans("1", " ")
print("maketrans: " + str(dato.translate(rd)))
print("-----------------")

#PARTITION: separa un texto desde la palabra que le digo
dato="a mi me gusta mucho el melon"
rd=dato.partition("gusta")
print("partition: " + str(rd))
print("-----------------")

#REPLACE:
dato="Me gusta programar en PHP, es un excelente lenguaje"
rd=dato.replace("PHP", "Python")
print("replace: " + str(rd))

dat="Me gusta programar en PHP, PHP es un excelente lenguaje y php es libre"
rd=dat.replace("PHP", "Python")
print("replace: " + str(rd))

rt=dat.replace("PHP", "Python", 2)
print("replace: " + str(rt))
print("-----------------")

#SPLIT: separa nuestro texto en palabras
dato="Esto es un demo de texto"
dat="Esto#es#un#demo de#texto"
rd=dato.split()
rt=dato.split("#")
print("split: " + str(rd))
print("split: " + str(rt))
print("-----------------")

#SPLITLINES: para separar salto de linea en mismas lineas
dato="Esto es la pirmera linea \n Esto es la segunda linea \n esta la tercera"
rd=dato.splitlines()
print("splitlines: " + str(rt))
print("-----------------")

#STRIP
dato=",,,,,,,,Melon......."
rd=dato.strip(",.")
print("strip: " + str(rd))
print("-----------------")

#SWAPCASE: invierte mayusuclas y minusculas
dato="Saludos. Mi NombrE es JaVier"
rd=dato.swapcase()
print("swapcase: " + str(rd))
print("-----------------")

#TITLE: la primera letra de cada palbra la convierte en mayuscula
dato="hola mi nombre es javier y tengo 27 años"
rd=dato.title()
print("title " + str(rd))
print("-----------------")

#COMENTARIOS LARGOS
"""
Esto es un comentario de parrafo 
"""