frutas=["pera", "limon", "sandia", "platano", "mango"]
contador=0
for fru in frutas:
    contador+=1
    if(fru=="sandia"):
        print(f"Mi fruta favorita es: {fru} y está en la posicion: {contador}")
    else:
        print(f"todas las demas frutas: {fru}")

#break me sirve para romper el ciclo
lista=[1,2,3,4,5,6,7,8,9]
total=0
for x in lista:
    total+=x
    if x==6:
        break
    print(f"El total de la lista es {total}")

#continue
for x in lista:
    if x==6:
        continue #suma todos menos el 6
    total += x
    print(f"El total de la lista es {total}")

 