#crear una funcion que te sume N argumentos sin la funcion sum
def suma(*num):
    sumando = 0
    for n in num[:]: #me muestra todos los numeros
        print(n)
        sumando+=n
    return sumando

sumar=suma(1,2,3,4)
print(f"La suma es: {sumar}")

"""
tupla[:] crea una copia nueva de la tupla.
tupla es solo una referencia a la original.
"""

#el mayor de dos numeros sin la funcion max
def mayor(*num):
    mayor = num[0]
    for n in num[1:]: #comienza a recorrer desde la pos 1
        if mayor < n:
            mayor = n
    return mayor

mayorQ=mayor(-5,1,2,20,-1,3,4,8)
print(f"La mayor es: {mayorQ}")