def funcionKey(**nombres):
    for key, val in nombres.items():
        print(f"La llave es: {key} -> y el valor es: {val}")

demo=funcionKey(nom="Rodrigo", ap="villanueva", am="nieto", lenguaje="python", carrera="sistemas")
print(demo)