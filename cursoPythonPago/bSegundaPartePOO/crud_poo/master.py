#FUNCIONES PARA EL MENU

from conexion import Dao
import conexion
import funciones

def MenuPrincipal():
    conectar = Dao()
    bandera = True
    while bandera == True:
        print("#### MENU PRINCIPAL ####")
        print("1.- Clientes")
        print("2.- Mostrar Cliente")
        print("3.- Insertar Cliente")
        print("4.- Actualizar Cliente")
        print("5.- Borrar Cliente")
        print("6.- Salir")
        opc = int(input("Selecciona una Opción: "))
        if opc > 0 and opc < 7:
            if opc == 1:
                try:
                    clientes = conectar.listarClientes()
                    if len(clientes) > 0:
                        funciones.imprimir(clientes)
                    else:
                        print("No hay registros")
                except:
                    print("No se pudo ejecutar la consulta")

            elif opc == 2:
                try:
                    nombre=input("Ingresa el nombre del cliente a mostrar: ")
                    cliente = conectar.mostrarClientes(nombre)
                    if len(cliente) > 0:
                        funciones.imprimir(cliente)
                    else:
                        print("No hay registros")
                except:
                    print("No se pudo ejecutar la consulta")

            elif opc == 3:
                try:
                    nombre=input("Ingresa el nombre del cliente a insertar: ")
                    ap=input("Ingresa el apellido paterno del cliente a insertar: ")
                    am=input("Ingresa el apellido materno del cliente a insertar: ")
                    creditos=input("Ingresa los creditos del cliente a insertar: ")
                    conectar.insertarCliente(nombre,ap,am,creditos)
                except:
                    print("No se pudo ejecutar la consulta")


            elif opc == 4:
                try:
                    nombre=input("Ingresa el nombre del cliente a actualizar: ")
                    creditos=int(input("Ingresa los creditos del cliente a actualizar: "))
                    print("llego hasta aqui")
                    conectar.actualizarCliente(creditos, nombre)
                    print("pero aqui NO llegó hasta aqui")
                except:
                    print("No se pudo ejecutar la consulta")

            elif opc == 5:
                try:
                    nombre=input("Ingresa el nombre del cliente a borrar: ")
                    conectar.borrarCliente(nombre)
                except:
                    print("No se pudo ejecutar la consulta")

            else:
                print("Saliendo del sistema.")
                break


MenuPrincipal()