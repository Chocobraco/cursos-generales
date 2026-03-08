#COMPLEMENTOS DEL ARCHIVO MASTER
def imprimir(clientes):
    print("\nClientes: \n")
    contador = 0
    for cli in clientes:
        contador += 1
        print(f"{contador}.- Cliente: Codigo {cli[0]} Nombre: {cli[1]} {cli[2]} {cli[3]} y creditos {cli[4]}")
    print("#############################\n")
