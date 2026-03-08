def pedirInt():
    bandera=True
    numOpo=0
    while bandera==True:
        try:
            a=int(input("Ingresa un numero entero: "))
            bandera=False
            return a
        except TypeError:
            print("Existe un error al cargar el dato")
            numOpo+=1
            print(f"Es tu oportunidad {numOpo} de 3")
            if numOpo>3:
                print("Ocupaste el numero de oportunidades permitidol \n Hasta luego")
                bandera=False
            else:
                continue

a=pedirInt()
b=pedirInt()
c=pedirInt()
suma=0

if(type(a)==int and type(b)==int and type(c)==int):
    suma=a+b+c
    print(f"La suma es: {suma}")
else:
    print("Uno de los valores no es entero")
