#Pasos: 
#1--Importamos sqlite3
#2--creamos la conexion
#3--creamos el puntero/cursor
#4--Manejar los resultados query(Create, Read, Update, Delete)
#5--Cerrar puntero
#6--Cerrar conexion

#1
import sqlite3


#2
miConexion=sqlite3.connect("PrimeraBase")

#3
miCursor=miConexion.cursor()

#miCursor.execute("CREATE TABLE PRODUCTOS (NOMBRE_ARTICULO VARCHAR(50), PRECIO INTEGER, SECCION VARCHAR (20))")
#miCursor.execute("INSERT INTO PRODUCTOS VALUES ('BALON', 15, 'DEPORTES')")

#variosProductos=[
#	("Camiseta", 10, "Deportes"),
#	("Jarron", 90, "Ceramica"),
#	("Camion", 20, "Jugueterias")
#]
#miCursor.executemany("INSERT INTO PRODUCTOS VALUES (?,?,?)", variosProductos)

miCursor.execute("SELECT * FROM PRODUCTOS")

variosProductos=miCursor.fetchall() #se utiliza para devolver una lista con todos los registros que nos devuelve sql 

for producto in variosProductos:
	print("Nombre artículo: ", producto[0], " Seccion: ", procuto[2])

miConexion.commit()
#6
miConexion.close()
