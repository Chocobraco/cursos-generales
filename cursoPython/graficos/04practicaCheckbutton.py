from tkinter import *
root=Tk()
root.title("ejemplo")

foto=PhotoImage(file="punto.png")
Label(root, image=foto).pack()

Label(root, text="Eligen destinos: ", width=50).pack()

playa=IntVar()
montagna=IntVar()
turismoRural=IntVar()

def opconesViaje():
	opcionEscogida=""

	if (playa.get()==1):
		opcionEscogida+=" playa"
	if (montagna.get()==1):
		opcionEscogida+=" montaña"
	if (turismoRural.get()==1):
		opcionEscogida+=" Turismo Rural"

	textoFinal.config(text=opcionEscogida)

frame=Frame(root)
frame.pack()


Checkbutton(frame, text="Playa", variable=playa, onvalue=1, offvalue=0, command=opconesViaje).pack()
Checkbutton(frame, text="Montaña", variable=montagna, onvalue=1, offvalue=0, command=opconesViaje).pack()
Checkbutton(frame, text="Turismo rural", variable=turismoRural, onvalue=1, offvalue=0, command=opconesViaje).pack()

textoFinal=Label(frame)
textoFinal.pack()

root.mainloop()