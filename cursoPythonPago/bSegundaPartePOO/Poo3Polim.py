class Carro:
    def __init__(self, nom, mod, color, precio):
        self.nom = nom
        self.mod = mod
        self.color = color
        self.precio = precio

    def Descripcion(self):
        print(f"Nombre: {self.nom} Modelo: {self.mod}, Color: {self.color}, Precio: {self.precio}")

c1 = Carro("Versa", "2021", "Negro", "150000")
c1.Descripcion()

class Chevrolet(Carro):
    def __init__(self, nom, mod, color, precio):
        super().__init__(nom,mod,color,precio)

    def Marca(self, marca):
        print(f"Nombre: {self.nom} Modelo: {self.mod}, Color: {self.color}, Precio: {self.precio}, Marca: {marca}")

    def Seguro(self, seguro):
        if self.nom == "Onix":
            print("El seguro de tu Onix es Gratuito")
        else:
            print(f"Costo de tu Seguro es: {seguro}")
c2 = Chevrolet("Aveo", "2022", "Blanco", "100000")
c2.Marca("Chevrolet")
c2.Seguro(15000)


