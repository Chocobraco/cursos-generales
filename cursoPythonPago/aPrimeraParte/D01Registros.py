# Un registro es un dispositivo para contener datos que pueden tener diferente tipo. Los
# registros normalmente están asociados a dispositivos externos de almacenamiento como
# discos. Algunos lenguajes de programación tienen un tipo especial de datos para
# representar registros.
# Python no dispone en su librería estándar este tipo de datos, sin embargo, se puede usar
# una variable de tipo lista como un recipiente natural para almacenar un registro puesto
# que las listas en Python pueden contener componentes de diferente tipo y además pueden
# modificarse.

#Primer
datos=[]
reg=[1,2,3,4,5]
datos=datos+[reg]
print(datos)
reg2=["juan","pedro","erika"]
datos+=[reg2]
reg3=[]
nom=input("Ingrese el nombre: ")
reg3.append(nom)
datos+=[reg3]
print(datos)
