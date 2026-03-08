import io

#####
#ESCRIBIR

#1. Abro
archivo = open("datos.txt","w")
#2. Escribo
texto="Php\n"
archivo.write(texto)
texto="Python\n"
archivo.write(texto)
frase="Bienvenido al trabajo de archivos\n en python"
archivo.write(frase)
print("Registro exitoso" + "\n")
#3. Cierro
archivo.close()

######
#LEER

#1. Abro
archivo = open("datos.txt","r")
#2. Leo y almaceno en variable
texto=archivo.read()
#3. Cierro
archivo.close()
print("Leyendo un archivo completo: " + texto + "\n")

######
#LEER ENTRE LINEAS
#1. Abro
archivo = open("datos.txt","r")
#2. Leo y almaceno en variable
texto=archivo.readlines()
#3. Cierro
archivo.close()
for lin in texto:
    print("Leyendo un archivo por linea: " + lin)
print("\n")

#####
# Evitar Error de Escritura
bandera = True
while bandera == True:
    nombre = input('Ingrese el nombre del archivo: ')
    try:
        arch = open(nombre + '.txt', 'r')
    except FileNotFoundError:
        print('El archivo no existe')
        crear = input('Digite 1 si desea crear este archivo: ')
        if crear == '1':
            arch = open(nombre + '.txt', 'w')
        else:
            continue
    bandera = False

