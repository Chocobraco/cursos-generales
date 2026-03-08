"""
Los diccionarios son colecciones de datos con un formato especial
que permite definir y acceder a los componentes únicamente mediante
una clave.

Cada componente de un diccionario es un par clave:valor y se
escriben entre llaves, separados por comas con la siguiente sintaxis:
    {clave: valor, clave: valor, clave: valor, ..., clave: valor}

Las claves pueden ser de diferentes tipos y los datos también pueden
ser de diferentes tipos, inclusive listas o tuplas. No se pueden
modificar las claves pero si se pueden modificar los valores que
están asociados a las claves.

Los componentes de un diccionario no están en un orden específico
"""

#clase 1
dic={"nom":"javier", "ap":"galan", "edad":27, "lenguaje":"java"}

#quiero saber el valor de nombre
print(dic["nom"])

#clase 2
prueba_deportiva = {
    'Jorge': 500,
    'Diana': 600,
    'Rodrigo': 800,
    'Julia': 750,
    'Li': 900,
    "lista": [1, 2, 3],
}

nota=prueba_deportiva
print(nota)

#clase 3
#coger el valor x de una lista dentro de un diccionario
print(nota["lista"][1])

#dar valor a claves-valor
v1,v2,v3,v4,v5,v6=nota
print(v1,v2,v3,v4,v5,v6)

for dato in nota:
    print(dato)

#clase 4
import random
personas = ["Alex", "Bob", "Carol", "Dave", "Flow", "Katie", "Nate"]
dic_descuentos = {per:random.randint(1,100) for per in personas}  # Esta línea es incorrecta
print(dic_descuentos)

#clase 5
# Unir dos listas con el metodo zip
pais = ["China", "India", "Estados Unidos", "Indonesia"]
poblacion = [1391, 1364, 327, 264]

lista_poblacion = list(zip(pais, poblacion)) #haz una lista llamda zip de:()
print(lista_poblacion)

for pai,pob in zip(pais,poblacion):
    print(f"en {pai} hay {pob} millones de estudiantes")

#clase 6
dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabados", "Domingos"]
temp = [30.5, 32.6, 31.8, 33.4, 29.8, 30.2, 29.9]

dic_temperaturas={dias:temp for (dias,temp) in zip(dias,temp)}
print(dic_temperaturas)

#clase 7
dic_descuentos = {per: random.randint(1, 100) for per in personas}
print(dic_descuentos)

print("##########  Descuento Mayores a 50 ##########")

salida = {personas: dic for (personas, dic) in dic_descuentos.items() if dic > 50}
print(salida)



