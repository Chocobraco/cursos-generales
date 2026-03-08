#para crear ventanas emergentes:
#--1º--Importamos la libreria de tkinter "messagebox"
#--2º--Creamos una funcion que contruya la ventana emergente
#--3º--El siguiente paso será decir cuando será ejecutado esa funcion
from tkinter import *

from tkinter import messagebox #--2º

root=Tk()


def infoAdicional(): #--3º
	messagebox.showinfo("Procesador de Javier", "Procesador de texto OMG")

def avisoLicencia():
	messagebox.showwarning("Licencia", "producto bajo la licencia de Javier")

def salirAplicacion():
	#BOTON YES-NO
	#valor=messagebox.askquestion("Salir", "¿Deseas salir de la aplicacion?")

	#B0TON OK-CANCEL
	valor=messagebox.askokcancel("Salir", "¿Deseas salir de la aplicacion?")
	if(valor==True):
		root.destroy()

def cerrarDocumento():
	valor=messagebox.askretrycancel("Reintentar", "No es posible cerrar documento")
	if(valor==False):
		root.destroy()

barraMenu=Menu(root)
root.config(menu=barraMenu, width=300, height=300)

#establecemos cuantos elementos tendrá nuestro menu
archivoMenu=Menu(barraMenu, tearoff=0)
#agregamos un subelemento
archivoMenu.add_command(label="Nuevo")
archivoMenu.add_command(label="Guardad como")
archivoMenu.add_command(label="Guardad")
#separamos las tres anteriores de las dos siguientes con una linea
archivoMenu.add_separator()
archivoMenu.add_command(label="Cerrar", command=cerrarDocumento)
archivoMenu.add_command(label="Salir", command=salirAplicacion)

#-------------
archivoEdicion=Menu(barraMenu, tearoff=0)
#agregamos un subelemento
archivoEdicion.add_command(label="Copiar")
archivoEdicion.add_command(label="Cortar")
archivoEdicion.add_command(label="Pegar")
#separamos las tres anteriores de las dos siguientes con una linea
archivoEdicion.add_separator()
archivoEdicion.add_command(label="Linea")
archivoEdicion.add_command(label="Texto", command=avisoLicencia)
#-------------
archivoHerramientas=Menu(barraMenu)

#-------------
archivoAyuda=Menu(barraMenu)
#agregamos un subelemento
archivoAyuda.add_command(label="Acerca de...", command=infoAdicional)

barraMenu.add_cascade(label="Archivo", menu=archivoMenu)
barraMenu.add_cascade(label="Edicion", menu=archivoEdicion)
barraMenu.add_cascade(label="Herramientas", menu=archivoHerramientas)
barraMenu.add_cascade(label="Ayuda", menu=archivoAyuda)

root.mainloop()