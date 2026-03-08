#Pedir al usuario su edad y devolver si es menor o mayor de edad
edad=int(input('Edad: '))
if(edad > 0 and edad < 100):
    if(edad >= 18):
        print("Eres mayor de edad")
    elif(edad < 18):
        print("Eres menor de edad")
else:
    print("La edad no es valida")