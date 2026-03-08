class Coche():

	#creamos un metodo constructor
	#la funcion de un metodo constructor es la de dar un estado inicial al objeto/instancia
	def __init__(self):

		#propiedades
		self.__largoChasis=250 
		self.__anchoChasis=120
		self.__ruedas=4
		self.__enmarcha=False

	#comportamientos (metodos)
	#un metodo es una funcion especial que pertenece a la clase
	#una funcion no pertenece a ninguna clase
	def arrancar(self,arrancamos):
		self.__enmarcha=arrancamos

		if(self.__enmarcha):
			chequeo=self.chequeo_interno()

		if(self.__enmarcha and chequeo):
			return"El coche está en marcha"
		elif(self.__enmarcha and chequeo==False):
			return "algo ha dio mal en el chequeo. No podemos arrancar"
		else: 
			return "El coche está parado"

	def estado(self):
		print("el coche tiene ", self.__ruedas, " ruedas. Un ancho de: ", self.__anchoChasis, "y un largo de ",
			self.__largoChasis)

	def chequeo_interno(self):
		print("realizando chequeo interno")

		self.gasolina="ok"
		self.aceite="ok"
		self.puertas="cerradas"

		if(self.gasolina=="ok" and self.aceite=="ok" and self.puertas=="cerradas"):
			return True
		else: 
			return False
		

#creamos un objeto/instancia/ejemplar
#intanciar una clase/ejemplarizar la clase/crear un objeto
miCoche=Coche()
print(miCoche.arrancar(True))
miCoche.estado()

print("----A continuacion creamos nuestro segundo objeto----")

miCoche2=Coche()
print(miCoche2.arrancar(False))
miCoche.estado()