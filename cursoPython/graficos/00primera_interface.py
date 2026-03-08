from tkinter import *

raiz=Tk()

raiz.title("Ventana de pruebas")

#raiz.resizable(0,0) #para que no se pueda redimensionar la ventana

#raiz.iconbitmap("imagen.ico") #para cambiar el icono de la barra del titulo

#raiz.geometry("650x350")

raiz.config(bg="blue")#color de fondo

miFrame.config(bd=45)

miFrame.config(relief="groove")

miFrame.config(cursor="hand2")

miFrame=Frame()

miFrame.pack()

miFrame.config(bg="red")

miFrame.config(width="650", height="350")

miFrame.config(bd=35)

miFrame.config(relief="sunken")

miFrame.config(cursor="pirate")

raiz.mainloop() #esta isntruccion estará siempre en el último lugar