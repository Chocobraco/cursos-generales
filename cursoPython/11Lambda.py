#Manera tradicional:
'''def area_triangulo(base, altura):
	return(base*altura)/2

triangulo1=area_triangulo(7,5) #resultado=17.5
triangulo2=area_triangulo(4,6) #resultado=12

print (triangulo1)
print (triangulo2)'''


#Funcion lambda
area_triangulo=lambda base,altura:(base*altura)/2

triangulo1=area_triangulo(7,5) #resultado=17.5
triangulo2=area_triangulo(4,6) #resultado=12

print (triangulo1)
print (triangulo2)

##otro ejemplo
al_cubo=lambda numero:pow(numero,3)
#al_cubo=lambda numero:numero**3

print(al_cubo(12))

destacar_valor=lambda comision:"¡{}! €".format(comision)

comision_ana=15585

print(destacar_valor(comision_ana))