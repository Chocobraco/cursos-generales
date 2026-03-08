#--1º--Creamos el menu y despues creamos las ventanas del menu
#--2º--damos funcionalidad a las ventanas
#--3º--Creamos los cuadros (Entry) de texto dentro de un frame
#--4º--Damos nombre a los cuadros
#--5º--Creamos y Posicionamos un Scroll para el cuadro comentarios
#--6º--Creamos los botones
#--7º--Al pulsar en conectar, se abrirá la BBDD, y al salir, se cerrará
#--8º--Creamos variables para poder insertar lo escrito en la BBDD
#--9º--Creamos funcion para borrar los campos
#--10º--Creamos funcion para insertar datos en la base de datos
#--11º--Creamos funcion para leer
#--12º--Creamos funcion para actualizar
#--13º--Creamos funcion para Borrar campos

from tkinter import *
from tkinter import messagebox
import sqlite3

#-------------FUNCIONES
#--7º--Al pulsar en conectar, se abrirá la BBDD, y al salir, se cerrará
def conectarPulsado():	
	#Creamos la base de datos
	miConexion=sqlite3.connect("DatosClientes")
	miCursor=miConexion.cursor()

	#para que no haya fallo en caso de pulsar dos veces: 
	#si se pulsa y la base de datos no está creada:
	try:
		miCursor.execute('''
			CREATE TABLE DATOSUSUARIOS (
			ID INTEGER PRIMARY KEY AUTOINCREMENT,
			NOMBRE_USUARIO VARCHAR(50), 
			APELLIDO VARCHAR(50),
			PASSWORD VARCHAR(50),
			DIRECCION VARCHAR(50),
			COMENTARIO VARCHAR(200))
			''')

		messagebox.showinfo("BBDD", "BBDD creada con éxito.")

	#si se pulsa, la BBDD está creada y devuelve una excepcion
	except: 
		messagebox.showwarning("Atencion", "BBDD ya está creada")

def salirPulsado():
	#al pulsar, primero saltará un aviso: 
	valor=messagebox.askquestion("Salir", "¿Desea salir de la aplicacion?")

	if valor=="yes":
		raiz.destroy()

#--9º--Creamos funcion para borrar los campos
def limpiarCampos():
	miID.set("")
	miNOMBRE.set("")
	miAPELLIDO.set("")
	miPASS.set("")
	miDIRECCION.set("")
	cuadroComentario.delete(1.0, END)

#--10º--Creamos funcion para insertar datos en la base de datos
def crear():
	miConexion=sqlite3.connect("DatosClientes")
	miCursor=miConexion.cursor()
	miCursor.execute("INSERT INTO DATOSUSUARIOS VALUES(NULL, ?, ?, ?, ?, ?)",
					(miNOMBRE.get(), miAPELLIDO.get(), miPASS.get(), miDIRECCION.get(), cuadroComentario.get(1.0, END)))
	miConexion.commit()
	messagebox.showinfo("BBDD", "Registro insertado con éxito")

#--11º--Creamos funcion para leer
def leer():
	miConexion=sqlite3.connect("DatosClientes")
	miCursor=miConexion.cursor()
	miCursor.execute("SELECT * FROM DATOSUSUARIOS WHERE ID=" + miID.get())

	elUsuario=miCursor.fetchall()

	for i in elUsuario:
		miID.set(i[0])
		miNOMBRE.set(i[1])
		miAPELLIDO.set(i[2])
		miPASS.set(i[3])
		miDIRECCION.set(i[4])
		cuadroComentario.insert(1.0, i[5])

	miConexion.commit()

#--12º--Creamos funcion para actualizar
def actualizar():
    miConexion = sqlite3.connect("DatosClientes")
    miCursor = miConexion.cursor()

    # Usamos parámetros sustituidos para prevenir inyecciones SQL
    miCursor.execute("UPDATE DATOSUSUARIOS SET NOMBRE_USUARIO=?, APELLIDO=?, PASSWORD=?, DIRECCION=?, COMENTARIO=? WHERE ID=?",
                    (miNOMBRE.get(), miAPELLIDO.get(), miPASS.get(), miDIRECCION.get(), cuadroComentario.get("1.0", END), miID.get()))

    miConexion.commit()
    messagebox.showinfo("BBDD", "Datos actualizados")

#--13º--Creamos funcion para Borrar campos
def eliminar():
	miConexion=sqlite3.connect("DatosClientes")
	miCursor=miConexion.cursor()
	miCursor.execute("DELETE FROM DATOSUSUARIOS WHERE ID=?",
					miID.get())
	miConexion.commit()
	messagebox.showinfo("BBDD", "Usuario eliminado con éxito.")

#---------
#--CODIGO

raiz=Tk()
raiz.title("Mi primera práctica") #ponemos un titulo a la ventana
raiz.geometry("650x450")

#creamos el menu
miMenu=Menu(raiz)
raiz.config(menu=miMenu, width=450, height=300)

#-------

#--2º--damos funcionalidad a las ventanas
archivoMenu=Menu(miMenu, tearoff=0)
archivoMenu.add_command(label="Conectar", command=conectarPulsado)
archivoMenu.add_command(label="Salir", command=salirPulsado)

BorrarMenu=Menu(miMenu, tearoff=0)
BorrarMenu.add_command(label="Borrar datos", command=limpiarCampos)

BBDDMenu=Menu(miMenu, tearoff=0)
BBDDMenu.add_command(label="Create", command=crear)
BBDDMenu.add_command(label="Read", command=leer)
BBDDMenu.add_command(label="Update", command=actualizar)
BBDDMenu.add_command(label="Delete", command=eliminar)

AyudaMenu=Menu(miMenu, tearoff=0)
AyudaMenu.add_command(label="licencia")
AyudaMenu.add_command(label="acerca de...")

#-----

#--1º--creamos las ventanas del menu
miMenu.add_cascade(label="BBDD", menu=archivoMenu)
miMenu.add_cascade(label="Borrar", menu=BorrarMenu)
miMenu.add_cascade(label="CRUD", menu=BBDDMenu)
miMenu.add_cascade(label="Ayuda", menu=AyudaMenu)


#-----

#--3º--Creamos los cuadros (Entry) de texto dentro de un frame
miFrame=Frame(raiz)
miFrame.pack()

#--8º--Creamos variables para poder insertar lo escrito en la BBDD
miID=StringVar()
miNOMBRE=StringVar()
miAPELLIDO=StringVar()
miPASS=StringVar()
miDIRECCION=StringVar()

#--3º--Creamos los cuadros (Entry) de texto dentro de un frame
cuadroID=Entry(miFrame, textvariable=miID)
cuadroID.grid(row=0, column=1, padx=5, pady=15)
cuadroID.config(fg="red", justify="center")

cuadroNombre=Entry(miFrame, textvariable=miNOMBRE)
cuadroNombre.grid(row=1, column=1, padx=5, pady=15)
cuadroNombre.config(fg="green", justify="right")

cuadroApellido=Entry(miFrame, textvariable=miAPELLIDO)
cuadroApellido.grid(row=2, column=1, padx=5, pady=15)
cuadroApellido.config(fg="green", justify="right")

cuadroPass=Entry(miFrame, textvariable=miPASS)
cuadroPass.grid(row=3, column=1, padx=5, pady=15)
cuadroPass.config(show="*", justify="left")

cuadroDireccion=Entry(miFrame, textvariable=miDIRECCION)
cuadroDireccion.grid(row=4, column=1, padx=5, pady=15)
cuadroDireccion.config(fg="violet")

cuadroComentario=Text(miFrame, width=15, height=5)
cuadroComentario.grid(row=5, column=1, padx=5, pady=15)

#----
#--4º--Damos nombre a los cuadros
IDLabel=Label(miFrame, text="ID: ")
IDLabel.grid(row=0, column=0, sticky="w", padx=5, pady=15)

nombreLabel=Label(miFrame, text="Nombre: ")
nombreLabel.grid(row=1, column=0, sticky="w", padx=5, pady=15)

apellidoLabel=Label(miFrame, text="Apellido: ")
apellidoLabel.grid(row=2, column=0, sticky="w", padx=5, pady=15)

passLabel=Label(miFrame, text="Password: ")
passLabel.grid(row=3, column=0,  sticky="w", padx=5, pady=15)

direccionLabel=Label(miFrame, text="Direccion: ")
direccionLabel.grid(row=4, column=0,  sticky="w", padx=5, pady=15)

comentariosLabel=Label(miFrame, text="Comentarios ")
comentariosLabel.grid(row=5, column=0,  sticky="w", padx=5, pady=15)

#--5º--Creamos y Posicionamos un Scroll para el cuadro comentarios

#Creamos Scroll
miScrollVer=Scrollbar(miFrame, command=cuadroComentario.yview)

#Posicionamos Scroll a la caja
miScrollVer.grid(row=5, column=2, sticky="ns") #Sticky para adaptar Scroll a tamaño cuadro

#Posicionamos Scroll con texto de la caja
cuadroComentario.config(yscrollcommand=miScrollVer.set)



#--6º--Creamos los botones en otro Frame
frameBoton=Frame(raiz)
frameBoton.pack()

botonCreate=Button(frameBoton, text="Create", command=crear)
botonCreate.grid(row=0, column=1, padx=5, pady=5)

botonRead=Button(frameBoton, text="Read", command=leer)
botonRead.grid(row=0, column=2, padx=5, pady=5)

botonUpdate=Button(frameBoton, text="Update", command=actualizar)
botonUpdate.grid(row=0, column=3, padx=5, pady=5)

botonDelete=Button(frameBoton, text="Delete", command=eliminar)
botonDelete.grid(row=0, column=4, padx=5, pady=5)


raiz.mainloop()



