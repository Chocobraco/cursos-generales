#mostrar las tablas del 1 al 10
"""
for a in range (1, 11):
    for b in range (1, 11):
        print(f"{a} x {b} = {a*b}")
"""

#for para caracteres
"""
texto="Esto es un texto de ejemplo"
for t in texto:
    print(t)
"""

texto="Javier Galan Alba"
buscar="a"
contador=0
convertir=texto.lower()
for t in convertir:
    if(t == buscar):
        contador+=1
print(f"Existen {contador} letras en {buscar}")



