from tkinter import *
from tkinter import messagebox

raiz=Tk()

raiz.title("2 pagina de prueba")
raiz.geometry("350x400")

miMenu=Menu(raiz)
raiz.config(menu=miMenu)

BBDDmenu=Menu(miMenu, tearoff=0)
BBDDmenu.add_command(label="conectar")
BBDDmenu.add_command(label="salir")

Borrarmenu=Menu(miMenu, tearoff=0)
Borrarmenu.add_command(label="borrar datos")


CRUDmenu=Menu(miMenu, tearoff=0)
CRUDmenu.add_command(label="CREATE")
CRUDmenu.add_command(label="READ")
CRUDmenu.add_command(label="UPDATE")
CRUDmenu.add_command(label="DELETE")


Ayudamenu=Menu(miMenu, tearoff=0)
Ayudamenu.add_command(label="LICENCIA")




miMenu.add_cascade(label="BBDD", menu=BBDDmenu)
miMenu.add_cascade(label="Borrar", menu=Borrarmenu)
miMenu.add_cascade(label="CRUD", menu=CRUDmenu)
miMenu.add_cascade(label="Ayuda", menu=Ayudamenu)

raiz.mainloop()
