#####
# Pasar una lista a un archivo
#1. Abrir
f = open('datos3.txt', 'a')
#2. Almacenar datos en una lista
reg = [123, 20, 12.5, 'libro']
cod = reg[0]
cant = reg[1]
pre = reg[2]
nom = reg[3]

lista = str(cod) + ',' + str(cant) + ',' + str(pre) + ',' + nom + '\n'
#3. Escribir la lista en el archivo
f.write(lista)
#4. Cerrar la lista
f.close()

#####
# Leer los datos de la lista desde el archivo
#1. Abrir archivo
f = open('datos3.txt', 'r')
#2. Almacenar el variable linea
linea = f.readline()
#3. Eliminar caracteres que haya en la variable
s = linea.split(',')
#4. Creo variable y almaceno partes de la lista
cod = int(s[0])
cant = int(s[1])
pre = float(s[2])
nom = s[3]
#5. Creo lista y almaceno las variables
reg = [cod, cant, pre, nom]
print(reg)

f.close()
