# complemento del archivo master
def listar(clientes):
    print("\nClientes: ")
    contador = 0
    for cli in clientes:
        contador += 1
        print(f"{contador} .- Codigo: {cli[0]} Nombre: {cli[1]} {cli[2]} {cli[3]} y creditos: {cli[4]}")
    print("###########################\n")


def DatosClientes():
    codigo = int(input("Dame el código: "))
    nombre = input("Dame tu nombre: ")
    ap = input("Dame tu Apellido Paterno: ")
    am = input("Dame tu Apellido Materno: ")
    creditos = int(input("Dame los Creditos: "))

    clientes = (codigo, nombre, ap, am, creditos)
    return clientes


def DatosClientesActualizar(clientes):
    listar(clientes)  # Ver todos los clientes
    existe = False
    codigoActualizar = int(input("Dame el código a Actualizar: "))
    for cli in clientes:
        print(cli[0])
        if cli[0] == codigoActualizar:
            print(f"Dato encontrado {codigoActualizar}")
            existe = True
            break

    if existe:
        nombre = input("Dame tu nombre: ")
        ap = input("Dame tu Apellido Paterno: ")
        am = input("Dame tu Apellido Materno: ")
        creditos = int(input("Dame los Creditos: "))
        clientesE = (nombre, ap, am, creditos, codigoActualizar)
    else:
        clientesE = None

    return clientesE


def registroEliminar(clientes):
    listar(clientes)
    # print(f"Datos de Clientes: {clientes}")
    existe = False
    codigoEliminar = int(input("Dame el código a Borrar: "))
    for cli in clientes:
        print(cli[0])
        if cli[0] == codigoEliminar:  # 3==3
            print("Dato encontrado a Eliminar")
            existe = True
            break

    if not existe:  # Falso
        codigoEliminar = ""

    return codigoEliminar
