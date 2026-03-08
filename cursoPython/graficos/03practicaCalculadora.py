from tkinter import *

raiz=Tk()

miFrame=Frame(raiz)
miFrame.pack()

operacion=""
resultado=0
reset_pantalla=False
#---------Pantalla---------

###Una vez creados todos los botones, hacemos el siguiente paso:
numeroPantalla=StringVar() #crea una variable especial que almacena cadenas de texto.

#Lo primero que hacemos es la pantalla de la calculadora
pantalla=Entry(miFrame, textvariable=numeroPantalla)
	#Entry: constructor para crear un widget de entrada de texto en Tkinter.
	#textvariable=numeroPantalla: estableciendo una conexión entre el widget de entrada de texto y la variablenumeroPantalla
pantalla.grid(row=1, column=1, padx=10, pady=10, columnspan=4) #columnspan(columnas que ocupará)
pantalla.config(background="black", fg="#03f943", justify="right")

#--------Pulsaciones teclado----
def numeroPulsado(num):
	global operacion
	global reset_pantalla

	if reset_pantalla!="":
		numeroPantalla.set(num)
		reset_pantalla=False
	else: 
		numeroPantalla.set(numeroPantalla.get()+num)
	#set: Este método sirve para asignar un nuevo valor a la variable y, por consiguiente, actualizar el texto que se muestra en el widget de entrada de texto asociado.
	#get:vEste método obtiene el valor actual de la cadena almacenada en numeroPantalla

#--------Funcion suma-----
def suma(num):

	global operacion
	global resultado
	global reset_pantalla

	resultado+=int(num)
	operacion="suma"

	reset_pantalla=True

	numeroPantalla.set(resultado) #en la pantalla tiene que aparecer el resultado

#--------Funcion resta-----
num1=10
contador_resta=0

def resta(num):
	global operacion
	global resultado
	global num1
	global contador_resta
	global reset_pantalla

	if contador_resta==0:
		num1=int(num)
		resultado=num1

	else:
		if contador_resta==1:
			resultado=num1-int(num)
		else:
			resultado=int(resultado)-int(num)	

		numeroPantalla.set(resultado)
		resultado=numeroPantalla.get()

	contador_resta=contador_resta+1
	operacion="resta"
	reset_pantalla=True

#--------Funcion multiplicacion-----
contador_multi=0

def multi(num):
	global operacion
	global resultado
	global num1
	global contador_resta
	global reset_pantalla

	if contador_multi==0:
		num1=int(num)	
		resultado=num1

	else:
		if contador_multi==1:
			resultado=num1*int(num)
		else:
			resultado=int(resultado)*int(num)	

		numeroPantalla.set(resultado)
		resultado=numeroPantalla.get()

	contador_multi=contador_multi+1
	operacion="multiplicacion"
	reset_pantalla=True

#--------Funcion division-----
def division(num):
	global operacion
	global resultado
	global num1
	global contador_resta
	global reset_pantalla

	if contador_divi==0:
		num1=float(num)	
		resultado=num1

	else:
		if contador_divi==1:
			resultado=num1/float(num)
		else:
			resultado=float(resultado)/float(num)	

		numeroPantalla.set(resultado)		
		resultado=numeroPantalla.get()

	contador_divi=contador_divi+1
	operacion="division"
	reset_pantalla=True

#--------Funcion el_resultado----
def el_resultado():
	global operacion
	global resultado
	global num1
	global contador_resta
	global reset_pantalla

	if operacion=="suma":
		numeroPantalla.set(resultado+int(numeroPantalla.get()))
		resultado=0

	elif operacion=="resta":
		numeroPantalla.set(int(resultado)-int(numeroPantalla.get()))
		resultado=0
		contador_resta=0

	elif operacion=="multiplicacion":
		numeroPantalla.set(int(resultado)*int(numeroPantalla.get()))
		resultado=0
		contador_multi=0

	elif operacion=="division":
		numeroPantalla.set(int(resultado)/int(numeroPantalla.get()))
		resultado=0
		contador_divi=0

#---------Fila 1
boton7=Button(miFrame, text="7", width=3, command=lambda:numeroPulsado("7"))
boton7.grid(row=2, column=1)
boton8=Button(miFrame, text="8", width=3, command=lambda:numeroPulsado("8"))
boton8.grid(row=2, column=2)
boton9=Button(miFrame, text="9", width=3, command=lambda:numeroPulsado("9"))
boton9.grid(row=2, column=3)
botonDiv=Button(miFrame, text="/", width=3, command=lambda:div(numeroPantalla.get()))
botonDiv.grid(row=2, column=4)

#---------Fila 2
boton4=Button(miFrame, text="4", width=3, command=lambda:numeroPulsado("4"))
boton4.grid(row=3, column=1)
boton5=Button(miFrame, text="5", width=3, command=lambda:numeroPulsado("5"))
boton5.grid(row=3, column=2)
boton6=Button(miFrame, text="6", width=3, command=lambda:numeroPulsado("6"))
boton6.grid(row=3, column=3)
botonMulti=Button(miFrame, text="x", width=3, command=lambda:multi(numeroPantalla.get()))
botonMulti.grid(row=3, column=4)

#---------Fila 3
boton1=Button(miFrame, text="1", width=3, command=lambda:numeroPulsado("1"))
boton1.grid(row=4, column=1)
boton2=Button(miFrame, text="2", width=3, command=lambda:numeroPulsado("2"))
boton2.grid(row=4, column=2)
boton3=Button(miFrame, text="3", width=3, command=lambda:numeroPulsado("3"))
boton3.grid(row=4, column=3)
botonResta=Button(miFrame, text="-", width=3, command=lambda:resta(numeroPantalla.get()))
botonResta.grid(row=4, column=4)

#---------Fila 4
boton0=Button(miFrame, text="0", width=3, command=lambda:numeroPulsado("0"))
boton0.grid(row=5, column=1)
botonComa=Button(miFrame, text=",", width=3, command=lambda:numeroPulsado(","))
botonComa.grid(row=5, column=2)
botonIgual=Button(miFrame, text="=", width=3, command=lambda:el_resultado())
botonIgual.grid(row=5, column=3)
botonSuma=Button(miFrame, text="+", width=3, command=lambda:suma(numeroPantalla.get()))
botonSuma.grid(row=5, column=4)

raiz.mainloop()