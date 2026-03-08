midiccionario={"Alemania": "Berlin", "Francia": "Paris", "Reino Unido": "Londres", "España": "Madrid"}

print(midiccionario["Francia"])

midiccionario["Italia"]="Lisboa"
print(midiccionario)

midiccionario["Italia"]="Roma"
print(midiccionario)

del midiccionario["Reino Unido"]
print(midiccionario)

mitupla=["España", "Francia", "Reino Unido", "Alemania"]
midiccionario2={mitupla[0]:"Berlin", mitupla[1]:"Paris", mitupla[2]:"Londres", mitupla[3]:"Madrid",}
print(midiccionario2)

midiccionario3={23:"Jordan", "Nombre":"Michael", "Equipo": "Chicago", "anillos": [1991,1992,1993,1996,1997,1998]}
print(midiccionario3["anillos"])

midiccionario4={23:"Jordan", "Nombre":"Michael", "Equipo": "Chicago", "anillos":{"temporadas": [1991,1992,1993,1996,1997,1998]}}
print(midiccionario4["anillos"])

print(midiccionario4.keys())
print(midiccionario4.values())
print(len(midiccionario4))