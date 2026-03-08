def saludarPersonas(*personas):
    print(personas)
saludarPersonas("juan", "paco", "jose", "carlos", "miguel")

def saludarFor(*personas):
    for per in personas:
        print(f"Saludos {per} bienvenido. ")
saludarFor("juan", "paco", "jose", "carlos")

#funciones suma con *args
def sumarN(*num):
    r=sum(num)
    return r

ejemplo1=sumarN(1,2,3)
print(f"La suma es: {ejemplo1}")

#funcion mayor de dos numeros con *args
def mayorN(*num):
    r=max(num)
    return r
demo1=mayorN(1,2,3)
print(f"La mayor es: {demo1}")

#funcion menor de dos numeros con *args
def menorN(*num):
    r=min(num)
    return r
demo1=menorN(1,2,3)
print(f"La menor es: {demo1}")



