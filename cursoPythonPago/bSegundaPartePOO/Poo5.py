#   El polimorfismo consiste en tener varios méodo iguales pero
#en distintas clases
class Persona():
    def __init__(self, nom, ap, am):
        self.nom = nom
        self.ap = ap
        self.am = am

    def Descripcion(self, mensaje):
        print(f"Saludos {self.nom} {self.ap} {self.am} y el mensaje es: {mensaje}")
        print("Esto es del tipo Persona")


class Ingeniero(Persona):
    def __init__(self, nom, ap, am):
        super().__init__(nom, ap, am)

    def Descripcion(self, mensaje):
        print(f"Saludos {self.nom} {self.ap} {self.am} y el mensaje es: {mensaje}")
        print("Esto es del tipo Ingeniero")

class Arquitecto(Persona):
    def __init__(self, nom, ap, am):
        super().__init__(nom, ap, am)

    def Descripcion(self, mensaje):
        print(f"Saludos {self.nom} {self.ap} {self.am} y el mensaje es: {mensaje}")
        print("Esto es del tipo Arquitecto")

p1=Ingeniero("Juan", "Perez", "Chavez")
p1.Descripcion("Esto es el polimorfismo")

p1=Arquitecto("Arturo", "Villanueva", "Casas")
p1.Descripcion("Me encanta la natacion")
