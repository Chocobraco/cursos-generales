def personasL(nom,ap,am,*len):
    print(f"Saludos {nom}, {ap}, {am} \n")
    for l in len[:]:
        #print(f"Lenguajes: {l} \n")
        print(f"Manejas todos estos lenguajes: {len} \n")
        return True

per1=personasL("Juan","figueras", "muñoz", "java", "js", "python", "kotlin" )
print(per1)

def listaP(*nom):
    for count, val in enumerate(nom):
        print(f"Saludos {val} eres el numero {count+1}")
        if val=="andres":
            print("Felicidades Andres")

ejemplo=listaP("juan", "jose", "pedro", "antonio", "manolo", "andres")