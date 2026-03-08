from tkinter import *

raiz=Tk()


#---2ºcreamos el Identificador de los cuadros de texto
#---3ºCreamos los cuadros de texto
#---Funcion Sticky: Se utiliza para alojar lo indicado segun los puntos cardinales (NORTE SUR ESTE OESTE)

miFrame=Frame(raiz, width=1200, height=600)
miFrame.pack()

minombre=StringVar()

#---3ºCreamos los cuadros de texto
cuadroNombre=Entry(miFrame, textvariable=minombre)
cuadroNombre.grid(row=0, column=1, padx=25, pady=25) #el grid posicionará nuestro cuadro
cuadroNombre.config(fg="red", justify="center") #con esto aparecerá el texto en rojo y alineado

cuadroPass=Entry(miFrame)
cuadroPass.grid(row=1, column=1, padx=25, pady=25)
cuadroPass.config(show="*") #esto cambiará las letras en *

cuadroApellido=Entry(miFrame)
cuadroApellido.grid(row=2, column=1, padx=25, pady=25)

cuadroDireccion=Entry(miFrame)
cuadroDireccion.grid(row=3, column=1, padx=25, pady=25)

textoComentario=Text(miFrame, width=15, height=5)
textoComentario.grid(row=4, column=1, padx=10, pady=10)


#---Cremaos un Scroll
#Scroll es la barra de subir o bajar que suele estar en la derecha de la pantalla
scrollVertical=Scrollbar(miFrame, command=textoComentario.yview)
#commnad=textoComentario.yview(comando=Pertenece.(y=vertical, x=horizontal).view)

#---posicionamos scroll con el cuadro
scrollVertical.grid(row=4, column=2, sticky="nsew") #sticky(adapta el Scroll al tamaño)

#--Para poscionar el Scroll con el texto
textoComentario.config(yscrollcommand=scrollVertical.set)


#---2ºcreamos el Identificador de los cuadros de texto
nombreLabel=Label(miFrame, text="Nombre: ")
nombreLabel.grid(row=0, column=0, sticky="e", padx=15, pady=15)

apellidoLabel=Label(miFrame, text="Apellido: ")
apellidoLabel.grid(row=1, column=0, sticky="e", padx=15, pady=15)

passLabel=Label(miFrame, text="Password: ")
passLabel.grid(row=2, column=0, sticky="e", padx=15, pady=15)

direccionLabel=Label(miFrame, text="Direccion: ")
direccionLabel.grid(row=3, column=0, sticky="e", padx=15, pady=15)

comentariosLabel=Label(miFrame, text="Comentarios: ")
comentariosLabel.grid(row=4, column=0, sticky="e", padx=15, pady=15)


def codigoBoton():
	minombre.set("Juan")

botonEnvio=Button(raiz, text="Enviar", command=codigoBoton)
botonEnvio.pack()

raiz.mainloop()