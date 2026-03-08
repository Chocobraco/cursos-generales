"""
3.- Escribir un programa que pregunte al usuario 
por el número de horas trabajadas y el coste por hora. 
Después debe mostrar por pantalla la paga que le corresponde.

"""

horas=int(input("dime el numero de horas: "))
coste=int(input("dime el costo de la hora: "))
print("Te corresponde: " + str(horas*coste) + "€")