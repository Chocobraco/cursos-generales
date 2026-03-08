import sqlite3

miConexion=sqlite3.connect("GestionProductos")

miCursor=miConexion.cursor()

miCursor.execute('''
	CREATE TABLE PRODUCTOS (
	ID INTEGER PRIMARY KEY AUTOINCREMENT, 
	NOMBRE_ARTICULO VARCHAR (20) UNIQUE, 
	PRECIO INTEGER, 
	SECCION VARCHAR(50))
	''')

productos=[
	("pelota", 20, "juguetes")
	("pantalon", 15, "confeccion")
	("destornillador", 25, "ferreteria")
	("jarron", 45, "ceramica")
]

#create
miCursor.executemany("INSERT INTO PRODUCTOS VALUES (NULL,?,?,?), productos")

#read
miCursor.execute("SELECT * FROM PRODUCTOS WHERE SECCION='confeccion'")
productos=miCursor.fetchall() #esta funcion nos devuelve es un array con todos los registros que nos devuelva la consulta sql
print (productos)

#update
miCursor.execute("UPDATE PRODUCTOS SET PRECIO=35 WHERE NOMBRE_ARTICULO='pelota")

#delete
miCursor.execute("DELETE FROM PRODUCTOS WHERE ID=5")

miConexion.commit() #para que se ejecute lo programado

miConexion.close()