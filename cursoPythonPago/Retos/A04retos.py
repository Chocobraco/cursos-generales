#reto 8: Pedir un numero y devolver por pantalla: (n*(n+1))/2
#n=int(input("Dame un numero: "))
#suma = (n*(n+1))/2
#print("la suma es: " + str(suma))

#reto 9: pedir peso y altura y calcular el imc (p/h**2)
#peso=float(input("Dime cual es tu peso en kg: "))
#altura=float(input("Ahora dime tu altura en m: "))
#imc=peso/(altura**2)
#print("Tu indice de masa corporal es: " + str(imc))
#pero quiero que me de solo dos decimales
#imc=round(imc,2)
#print("Tu indice de masa corporal es: " + str(imc))

"""
reto 10. Calcular el peso total del pedido, sabiendo:
PesoPayaso=112g, PesoMuñeca=75g. Pedir por pantalla el numero
de payasos vendidos y el numero de muñecas vendidas.
"""
#pPayaso=112
#pMuneca=75
#nPa=int(input("Dime el numero de payasos: "))
#nMu=int(input("Dime el numero de muñecas: "))
#pesoTotal=(nPa*pPayaso)+(nMu*pMuneca)
#print("el peso del paquete es: " + str(pesoTotal) + " gramos")

#reto 11: pedir el nombre y el numero de veces que se quiere imprimir
#nombre=input("Dime tu nombre: ")
#num=input("Dime un numero: ")
#print((nombre + "\n") * int(num))

"""
reto 12: pedir nombre completo e imprimir: 
nombre minuscula, 
nombre mayuscula, 
iniciales mayusculas
"""
#nom=input("Dime tu nombre completo: ")
#print("Tu nombre es: " + nom.upper())
#print("Tu nombre es: " + nom.lower())
#print("Tu nombre es: " + nom.title())

"""
reto 13: pedir el nombre e imprimir el nombre el mayusculas 
y el numero de letras
"""
#nom=input("Dime tu nombre: ")
#print("<" + nom.upper() + ">" + " tiene: <" + str(len(nom))  + "> letras")

"""
reto 14: pedir frase y mostrar frase invertida
"""
#frase=input("Dime tu frase: ")
#inFrasePrin=frase[::-1] #desde el principio
#inFraseDos=frase[2::-1] #numero de caracteres desde inicio
#print("Frase invertida: " + str(inFrasePrin))
#print("Frase invertida: " + str(inFraseDos))

"""
reto 15: pedir frase y una vocal. Las vocales de la frase 
se muestran en mayusculas
"""
#frase=input("Dame la frase: ")
#vocal=input("Dame la vocal: ")
#print(frase.replace(vocal, vocal.upper()))

"""
retor 16: pedir fecha de nacimiento en formato dd/mm/aaaa
mostrar dia, mes y año
"""
fecha=input("Introduce en formato dd/mm/aaaa tu fecha nacimiento: ")
dia=fecha[:2]
mes=fecha[3:5]
age=fecha[6:]
print("El dia es: " + dia )
print("El mes es: " + mes )
print("El año es: " + age)