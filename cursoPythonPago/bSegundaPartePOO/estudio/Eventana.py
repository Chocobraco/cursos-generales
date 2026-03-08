from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from Econexion import DAO

class Ventana(Frame):
    dao=DAO()

    def __init__(self, master=None):
        super().__init__(master, width=1000, height=400)
        self.master=master
        self.pack()
        self.crear_widgets()
        self.CargarDatos()
        self.HabilitarText("disabled")
        self.HabilitarBotonesEventos("normal")
        self.HabilitarBotonesGuardar("disabled")
        self.bandera = "Guardar"

    def crear_widgets(self):
        frame1=Frame(self, bg="#B60F1A")
        frame1.place(x=0,y=0,width=800,height=600)

        self.btnNuevo=Button(frame1, text="Alta cliente", command=self.fNuevo, bg="black", fg="white")
        self.btnNuevo.place(x=15, y=50, width=90, height=40)

        self.btnActualizar=Button(frame1, text="Actualizar", command=self.fActualizar, bg="black", fg="white")
        self.btnActualizar.place(x=15, y=140, width=120, height=40)

        self.btnEliminar=Button(frame1, text="Eliminar", command=self.fEliminar, bg="black", fg="white")
        self.btnEliminar.place(x=15, y=220, width=90, height=40)

        ##################
        frame2=Frame(self, bg="#09436D")
        frame2.place(x=150, y=0, width=230, height=399)

        lbl1=Label(frame2, text="Codigo")
        lbl1.place(x=30, y=30)
        self.txtCodigo=Entry(frame2)
        self.txtCodigo.place(x=30, y=58, width=150, height=20)

        # Primer Etiqueta Nombre
        lbl2 = Label(frame2, text="Nombre: ")
        lbl2.place(x=30, y=95)
        self.txtNombre = Entry(frame2)
        self.txtNombre.place(x=30, y=125, width=150, height=20)

        # Primer Etiqueta Ap
        lbl3 = Label(frame2, text="Ap: ")
        lbl3.place(x=30, y=160)
        self.txtAp = Entry(frame2)
        self.txtAp.place(x=30, y=185, width=150, height=20)

        # Primer Etiqueta Am
        lbl4 = Label(frame2, text="Am: ")
        lbl4.place(x=30, y=215)
        self.txtAm = Entry(frame2)
        self.txtAm.place(x=30, y=245, width=150, height=20)

        # Primer Etiqueta Credito
        lbl5 = Label(frame2, text="Creditos: ")
        lbl5.place(x=30, y=270)
        self.txtCreditos = Entry(frame2)
        self.txtCreditos.place(x=30, y=300, width=150, height=20)

        # Botonos de guardado
        # Boton guardar
        self.btnGuardar = Button(frame2, text="Guardar", command=self.fGuardar, bg="#108EE9", fg="white")
        self.btnGuardar.place(x=20, y=340, width=90, height=40)

        # Boton Cancelar
        self.btnCancelar = Button(frame2, text="Cancelar", command=self.fCancelar, bg="#9A0812", fg="white")
        self.btnCancelar.place(x=120, y=340, width=90, height=40)

        # Grid
        # Sección de Para el Grid
        frame3 = Frame(self, bg="#ed3913")
        frame3.place(x=380, y=0, width=590, height=390)

        self.grid = ttk.Treeview(self, columns=("col1", "col2", "col3", "col4"))

        self.grid.column("#0", width=40, anchor=CENTER)
        self.grid.column("col1", width=90, anchor=CENTER)
        self.grid.column("col2", width=90, anchor=CENTER)
        self.grid.column("col3", width=90, anchor=CENTER)
        self.grid.column("col4", width=90, anchor=CENTER)

        self.grid.heading("#0", text="Código", anchor=CENTER)
        self.grid.heading("col1", text="Nombre", anchor=CENTER)
        self.grid.heading("col2", text="Apellido P", anchor=CENTER)
        self.grid.heading("col3", text="Apellido M", anchor=CENTER)
        self.grid.heading("col4", text="Creditos", anchor=CENTER)

        # Ponerlo
        self.grid.place(x=380, y=0, width=590, height=390)
        # Seleccionar uno solo
        self.grid['selectmode'] = 'browse'
        # Demo insert
        # self.grid.insert("",END,text="1", values=("Rodrigo","Villanueva","Nieto","10"))
        # self.grid.insert("",END,text="2", values=("Juan","Villanueva","Perez","20"))