# Ejemplo. Instrumentar una aplicación para almacenar en disco y listar los datos de
# artículos de una empresa mediante registros permanentes en el disco.
# Especificaciones
    # Componentes de cada artículo
        # Código del artículo (entero)
        # Cantidad de artículos (entero)
        # Precio del artículo (real)
        # Nombre del artículo (cadena de caracteres)

while True:
    nombre=input('Ingrese el nombre del archivo: ')
    try:
        arch=open(nombre+'.txt','r')
    except FileNotFoundError:
        print('El archivo no existe')
        crear=input('Digite 1 si desea crear este archivo: ')
        if crear=='1':
            arch=open(nombre+'.txt','w')
        else:
            continue
    break

while True:
    print('\n')
    print('1) Ingresar artículo')
    print('2) Lista de artículos')
    print('3) Salir')
    opc=int(input('Elija una opción: '))
    if opc==1:
        arch=open(nombre+'.txt','a')
        cod=int(input('Ingrese código: '))
        cant=int(input('Ingrese cantidad: '))
        pre=float(input('Ingrese precio: '))
        nom=input('Ingrese nombre: ')
        linea=str(cod)+','+str(cant)+','+str(pre)+','+nom+'\n'
        arch.write(linea)
        arch.close()
    elif opc==2:
        arch=open(nombre+'.txt','r')
        linea=arch.readline()
        while linea!='':
            reg=linea.split(',')
            print('Código: ',int(reg[0]))
            print('Cantidad: ',int(reg[1]))
            print('Precio: ',float(reg[2]))
            print('Nombre: ',reg[3])
            linea=arch.readline()
            arch.close()
    elif opc==3:
        print('Adiós')
        break