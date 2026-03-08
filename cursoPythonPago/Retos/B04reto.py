# 20.- Escribir un programa que pida al usuario dos números y devuelva su división.
#      Si el usuario no introduce números debe devolver un aviso de error
#      y si el divisor es cero también.

dividendo = float(input("Introduce el primer número (dividendo): "))
divisor = float(input("Introduce el segundo número (divisor): "))

if dividendo > 0 and divisor > 0:
    resultado = dividendo / divisor
    print(f"La división es: {resultado}")
else:
    print("Error: Tanto dividendo como divisor han de ser >0.")
