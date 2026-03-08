miLista=["María", "Pepe", "Marta", "Antonio"]
miLista2=["Oliver", "Sergio",]
miLista3=miLista+miLista2

#añadir elementos a la lista:
miLista.append("Sandra") #lo agrega al final
miLista.insert(2,"Javier") #lo agrega en la posicion indicada
miLista.extend(["Juan", "Ana", "Lucia"]) #agregamos unos cuantos

miLista.remove("Marta") #para eliminar elementos
miLista.pop() #para eliminar el ultimo elemento de la lista

print(miLista[:])
print(miLista[-2])
print(miLista[1:3])
print(miLista[:3])
print(miLista[2:])

print(miLista.index("Antonio")) #para que me devuelva la posicion/indice de lo indicado
print("Javier" in miLista) #para saber si está en la lista

print(miLista3[:])