# Funciones y métodos para manejo de archivos secuenciales en disco.
# El lenguaje Python provee las instrucciones para manejo de archivos en el disco.
# En la forma básica, la información que se puede almacenar en disco son cadenas de texto.

# Apertura de un archivo
# Esta función se usa para crear o abrir el archivo para su uso
# f=open(n,t)

# t: es el tipo de operación que se realizará con el archivo:
# Tipos de operación
# 'w' Crear el archivo y agregar datos. Si el archivo existe, lo borra y lo crea.
# 'a' Agregar datos al archivo. Si el archivo no existe lo crea y luego agrega.
# 'r' Leer datos del archivo
# 'r+' Leer y escribir en el archivo

# Escritura de texto en el archivo
# f.write(s)
# s es alguna variable que contiene la línea de texto
# Escribe en el archivo una línea de texto, normalmente finalizada con el carácter de fin de línea '\n'

# Lectura del contenido de un archivo
# v = f.readline()
# En donde v es alguna variable que recibe la línea de texto
# Lee una línea de texto del archivo hasta encontrar el carácter de fin de línea: '\n'
# Si no quedan líneas, retorna una línea vacía.
# Cierre de un archivo
# f.close()

# Al finalizar la operación con un archivo, debe cerrarse. En el ingreso de datos, esta
# operación se necesita para completar el ingreso de los datos al archivo en el disco.
# Detectar la posición actual del dispositivo de lectura del archivo
# p = f.tell()

# p contendrá un entero con la posición actual. La posición inicial en el archivo es 0.
# Ubicar el dispositivo de lectura del archivo en una posición especificada
# f.seek(d)
# d es el desplazamiento contado a partir del inicio que es la posición 0
