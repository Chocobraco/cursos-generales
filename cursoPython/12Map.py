class Empleado:
	def __init__(self, nombre, cargo, salario):

		self.nombre=nombre
		self.cargo=cargo
		self.salario=salario

	def __str__(self):
		return "{} que trabaja como {} tiene un salario de {}€".format(self.nombre, self.cargo, self.salario)

listaEmpleados=[
Empleado("juan", "director", 4000),
Empleado("javier", "jefe", 8000),
Empleado("aurora", "presidenta", 6500),
Empleado("Jose", "peon", 2000),
]

#funcion lambda
'''salarios_altos=filter(lambda empleado: empleado.salario>75000, listaEmpleados)
for empleado_salario in (salarios_altos):
	print(empleado_salario)'''

def calculo_comision(empleado):
	if(empleado.salario<=5000):
		empleado.salario=empleado.salario*1.03
	return empleado 

listaEmpleadosComision=map(calculo_comision, listaEmpleados)

for empleado in listaEmpleadosComision:
	print(empleado)