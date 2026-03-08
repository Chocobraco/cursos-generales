# Funciones para el menu
from conexion import DAO
import conexion
import funciones


def MenuPrincipal():
    conectar = DAO()
    bandera = True
    while bandera == True:
        print("#### MENU PRINCIPAL#####")
        print("1.-Listar Clientes")
        print("2.-Registrar Cliente")
        print("3.-Actualizar Cliente")
        print("4.-Borrar Cliente")
        print("5.-Salir")
        opc = int(input("Selecciona una Opción: "))
        if opc > 0 and opc < 6:
            if opc == 1:
                try:
                    clientes = conectar.ListarClientesP()
                    if len(clientes) > 0:
                        funciones.listar(clientes)
                    else:
                        print("No hay registros")
                except:
                    print("No se Pudo ejecutar la consulta")

            elif opc == 2:
                datos_curso = funciones.DatosClientes()
                print(f"Estos son los datos a insertar {datos_curso}")
                try:
                    conectar.registrarClientes(datos_curso)
                except:
                    print("No se pudo Agregar Datos")

            elif opc == 3:
                try:
                    clientes = conectar.ListarClientesP()
                    if len(clientes) > 0:
                        codigoCliente = funciones.DatosClientesActualizar(clientes)
                        print(f"Campo codigoCliente {codigoCliente}")
                        if codigoCliente:
                            conectar.actualizarCliente(codigoCliente)
                        else:
                            print("Codigo no encontrado para Actualizar .....\n")
                    else:
                        print("No hay Clientes")

                except:
                    print("Error Execp Master")

            elif opc == 4:
                try:
                    clientes = conectar.ListarClientesP()  # muestra clientes
                    if len(clientes) > 0:
                        dato_eliminar = funciones.registroEliminar(clientes)
                        print(f"Dato a Eliminar {dato_eliminar}")
                        if not (dato_eliminar == ""):  # Si no es Vacio
                            conectar.EliminarCurso(dato_eliminar)
                        else:
                            print("Codigo del curso no encontrado o Vacio ....")

                    else:
                        print("No hay Registros Para Eliminar")
                except:
                    print("Eliminar Except Master")

            elif opc == 5:
                print("Hasta Luego")
                bandera = False
        else:
            print("Opción no valida selecciona una opcion del 1-6")


MenuPrincipal()

