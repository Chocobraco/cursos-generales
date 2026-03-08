lista=["php", "python", "ruby", "java"]
# me muestra la pos 2 contando desde 0
print(lista[2])

# me muestra desde la pos 1 a la 2
print(lista[1:2])

# me muestra to menos los ultimos 2
print(lista[:2])
print(lista[-2])

# tamaño de la lista
print(len(lista))

#agregar valor al final
lista.append(10)

#agrega en posicion 2 objeto 20
lista.insert(2, 20)

print(lista)

lista2=["javier", "aurora", 23, 3]
lista3=lista+lista2
print(lista3)

#buscar elemento
print("aurora" in lista3)

#saber la pos del elemento en una lista
print(lista3.index("aurora"))

#contar numero elementos existen
lista3.count("javier")

#elimina el ultimo elemento de la lista
lista3.pop()

lista3.remove(20)
print(lista3)

#invertir orden de la lista
lista3.reverse()

lista3.sort()
print(lista3)

