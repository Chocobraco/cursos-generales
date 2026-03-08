#HERENCIA MULTIPLE
class animal():
    def __init__(self, nombre, raza, patas, pico):
        self.nombre = nombre
        self.raza = raza
        self.patas = patas
        self.pico = pico

    def saludo(self):
        print(f"Hola soy {self.nombre} y con raza: {self.raza}")

class perro(animal):
    def __init__(self, nombre, raza, patas, pico, ladrido):
        super().__init__(nombre, raza, patas, pico)
        self.ladrido = ladrido

    def hablar(self):
        print(f"{self.nombre} dice: {self.ladrido}")

class braco(perro):
    def __init__(self, nombre, raza, patas, pico, ladrido, olfato):
        super().__init__(nombre, raza, patas, pico, ladrido)
        self.olfato = olfato

    def detectar(self):
        print(f"{self.nombre} está oliendo con intensidad: {self.olfato}")
