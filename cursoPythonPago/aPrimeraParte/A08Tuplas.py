#las tuplas son listas inmutables. NO se puede cambiar informacion
frutas=("melon", "sandia", "melocoton", "platano", "piña")

#coger el valor x de la tupla
print(frutas[0])
print(frutas[3])

#tamaño de la tupla
print(len(frutas))

tupla2=(1,2,3,4,5)
tupla3=(True, False, True)
tupla4=(1,2,3,"jose", "pedro", [5,7,9],True)

#imprimir el valor de una lista dentro de una tupla
print(tupla4[5][2])

tupla5=("juan", "perez", "chavez", 45, 678675434)
#quiero dar nombre a los valores
nom,ap,am,edad,tel=tupla5
print(nom, ap, am, edad, tel)

#pasar tupla a lista
tupla_lista=list(tupla5)

#buscar elemento de una tupla
print("chavez" in tupla5)

#contar el numero de elementos
print(tupla5.count(6))

for datos in tupla5:
    print(datos)
    if datos=="perez":
        print(f"bienvenido {datos}")

