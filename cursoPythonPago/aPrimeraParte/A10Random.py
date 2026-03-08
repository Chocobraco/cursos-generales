import random

#Ejercicio 1
aleatorio = random.randrange(50)
if aleatorio > 18:
    print(f"Eres mayor de edad. Tienes {aleatorio} años")
else:
    print(f"Eres menor de edad. Tienes {aleatorio} años")

print("--------------")

#Ejercicio 2: quiero tomar valores de una lista
lista=[1,2,3,4,5,6,7]
print(random.choice(lista))

string="Pelotero"
print(random.choice(string))

lista2=["Juan", "Javier", "Aurora", "Sergio"]
print(random.choice(lista2))

transporte = ['bici', 'moto', 'coche', 'tren', 'avión']
opcion=random.choice(transporte)
print(f"Hoy viajaré en: {opcion}")
if opcion == "bici" or opcion == 'tren':
    print("Tiene que levantarte más temprano")
else:
    print(f"Te puedes levantar más tarde porque viajarás en: {opcion}")

print("--------------")

#Ejercicio 3: pedir un numero aleatorio entre dos valores
val=random.randint(1,20)
print(val)

#perdir un numero aleatorio entre dos valores y con opcion
val2=random.randrange(0,20, 2)
print(val2)

decimal=round(random.random(),4) #con cuatro decimales
print(decimal)

decimales2=round(random.uniform(1, 10),2)
print(decimales2)

print("--------------")

"""
Ejercicio:
quiero 5 sorteos y se obtiene para cada uno, un regalo de 10 diferentes
"""
regalos = ["Laptop", "Silla", "Mesa", "Xbox", "PC", "Mac", "Mouse", "Teclado", "Pantalla", "Monitor"]

for sorteo in range(5):
    premio = regalos[random.randint(0, 9)]
    print(f"Sorteo {sorteo + 1}, tu premio es: {premio}")

print("--------------")

"""
funcion suffle(). Esta función mezcla o cambia aleatoriamente el orden
de los elementos de una lista antes de realizar la seleccion de alguno de ellos
"""
lista = ["Rojo", "Amarillo", "Verde", "Gris", "Azul"]
random.shuffle(lista)
print(f"Colores Mezclados por primera Vez: {lista}")
print("######################\n")
random.shuffle(lista)
print(f"Colores Mezclados por Segunda Vez: {lista}")

"""
funcion sample(). Esta función devuelve de una lista de elementos 
un determinado numero de elementos diferentes elegidos al azar
"""
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(random.sample(lista, 4))
for valores in random.sample(lista, 4):
    print(f"Los valores son {valores}")

print("--------------")

"""
poblar una lista aleatoriamente
"""
lista = []
for x in range(20):
    lista.append(random.randint(0, 20))
print(lista)
promedio = sum(lista) / len(lista)
print(f"Promedio de los numeros es: {promedio}")
