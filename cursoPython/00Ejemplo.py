#--1º--Creamos el menu y despues creamos las ventanas del menu
#--2º--damos funcionalidad a las ventanas
#--3º--Creamos los cuadros (Entry) de texto dentro de un frame
#--4º--Damos nombre a los cuadros
#--5º--Creamos y Posicionamos un Scroll para el cuadro comentarios
#--6º--Creamos los botones
#--7º--Al pulsar en conectar, se abrirá la BBDD, y al salir, se cerrará

from tkinter import *
from tkinter import messagebox
import sqlite3

#--7
def pulsarConectar():
	miConexion=sqlite3.connect("datoscliente")
	miCursor=miConexion.cursor()
	
	try:
		miCursor.exectue('''
			CREATE TABLE DatosUsuarios (
			ID integer primary key autoincrement,
			Nombre varchar(50), 
			Apellido varchar(50),
			Pass varchar(50),
			Direccion varchar(50),
			Comentario varchar(200))
			''')
		messagebox.showinfo("BBDD", "BBDD creada con éxito")
	except:
		messagebox.showwarning("Atencion", "La BBDD ya está creada")

def pulsarSalir():
	valor=messagebox.askquestion("Salir", "¿Desea salir de la aplicacion?")

	if valor=="yes":
		raiz.destroy()

def actualizar():
	miConexion=sqlite3.connect("datoscliente")
	miCursor=miConexion.cursor()
	miCursor.execute("UPDATE DatosUsuarios set Nombre=" + miNOMBRE.get()+
		"', APELLIDO='" + MI)

raiz=Tk()
raiz.title("Ejemplo")
raiz.geometry("400x500")


#--1ºCreamos el menu
miMenu=Menu(raiz)
raiz.config(menu=miMenu)

#--2
BBDDmenu=Menu(miMenu, tearoff=0)
BBDDmenu.add_command(label="Conectar", command=pulsarConectar)
BBDDmenu.add_command(label="Salir", command=pulsarSalir)

#--1.1ºCreamos ventanas
miMenu.add_cascade(label="BBDD", menu=BBDDmenu)
miMenu.add_cascade(label="Borrar")
miMenu.add_cascade(label="CRUD")
miMenu.add_cascade(label="Ayuda")

#--3
miFrame=Frame()
miFrame.pack()

cuadroID=Entry(miFrame)
cuadroID.grid(row=0, column=1, padx=15, pady=15)

cuadroNombre=Entry(miFrame)
cuadroNombre.grid(row=1, column=1, padx=15, pady=15)

cuadroApellido=Entry(miFrame)
cuadroApellido.grid(row=2, column=1, padx=15, pady=15)

cuadroPass=Entry(miFrame)
cuadroPass.grid(row=3, column=1, padx=15, pady=15)

cuadroDireccion=Entry(miFrame)
cuadroDireccion.grid(row=4, column=1, padx=15, pady=15)

cuadroComentario=Text(miFrame, width=15, height=5)
cuadroComentario.grid(row=5, column=1, padx=15, pady=15)

#--4
textoID=Label(miFrame, text="ID: ")
textoID.grid(row=0, column=0, sticky="w", padx=15, pady=15)

textoNOMBRE=Label(miFrame, text="NOMBRE: ")
textoNOMBRE.grid(row=1, column=0, padx=15, pady=15)

textoAPELLIDO=Label(miFrame, text="APELLIDO: ")
textoAPELLIDO.grid(row=2, column=0, padx=15, pady=15)

textoPASS=Label(miFrame, text="PASSWORD: ")
textoPASS.grid(row=3, column=0, padx=15, pady=15)

textoDIRECCION=Label(miFrame, text="DIRECCION: ")
textoDIRECCION.grid(row=4, column=0, padx=15, pady=15)

textoCOMENTARIO=Label(miFrame, text="COMENTARIO: ")
textoCOMENTARIO.grid(row=5, column=0, padx=15, pady=15)

#--5
miScrollVer=Scrollbar(miFrame, command=cuadroComentario.yview)
miScrollVer.grid(row=5, column=2, sticky="ns")

cuadroComentario.config(yscrollcommand=miScrollVer.set)

#--6
miFrame2=Frame()
miFrame2.pack()

botonENVIAR=Button(miFrame2, text="ENVIAR")
botonENVIAR.grid(row=0, column=0, padx=10, pady=10)

botonCreate=Button(miFrame2, text="CREATE")
botonCreate.grid(row=0, column=1, padx=10, pady=10)

botonRead=Button(miFrame2, text="READ")
botonRead.grid(row=0, column=2, padx=10, pady=10)

botonUPDATE=Button(miFrame2, text="UPDATE")
botonUPDATE.grid(row=0, column=3, padx=10, pady=10)

botonDELETE=Button(miFrame2, text="DELETE")
botonDELETE.grid(row=0, column=4, padx=10, pady=10)




		

raiz.mainloop()





