class Coche():
	def __init__(self, modelo, potencia, consumo):
		self.modelo = modelo
		self.potencia = potencia
		self.consumo = consumo
		self.km_actuales = 0

	def especificaciones(self):
		print(f"Modelo: {self.modelo}")
		print(f"Potencia: {self.potencia} cv")
		print(f"Consumo: {self.consumo} litros")
		print(f"Kilometros actuales: {self.km_actuales}")

#Metodos Getter && Setter
	
	def actualizar_kilometros(self, kilometros):
		"""Actualiza km actuales del coche"""
		if kilometros > self.km_actuales: 
			self.km_actuales = kilometros
		else:
			print("Error: No se puede establecer un numero de km inferior al actual")

class Coche_Electrico(Coche):
	"""Esta clase representa un coche electrico"""
	def __init__(self, modelo, potencia, consumo): 
		super().__init__(modelo, potencia, consumo)
	
	def especificaciones(self):
		print(f"Modelo: {self.modelo}")
		print(f"Potencia: {self.potencia} cv")
		print(f"Consumo: {self.consumo} KWh/100km")
		print(f"Kilometros actuales: {self.km_actuales}")

coche_mercedes = Coche("mercedes", 150, 10)

coche_mercedes.km_actuales = 20000

coche_mercedes.especificaciones()

coche_mercedes.actualizar_kilometros(10000)

coche_tesla = Coche_Electrico("tesla", 200, 15)





