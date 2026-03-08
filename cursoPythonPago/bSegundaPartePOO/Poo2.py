#Sobre carga de métodos
class Persona:
    def __init__(self, especialidad):
        self.esp = especialidad
        self.cedula = 12345

    def Mensaje(self):
        print("Mensaje de la clase Persona")

    def NivelEspecialidad(self):
        print(f"Nivel de Especialidad {self.esp}")

class Obrero(Persona):  # Hereda de la clase Persona
    def __init__(self, especialidad):
        super().__init__(especialidad)

    def Mensaje(self):
        print("Mensaje de la clase Obrero")

    def NivelEspecialidad(self):
        print(f"Nivel de Especialidad Clase Obrero {self.esp}")


class Ingeniero(Persona):  # Hereda de la clase Persona
    def __init__(self, especialidad):
        super().__init__(especialidad)

    def Mensaje(self):
        print("Mensaje de la clase Ingeniero")

    def NivelEspecialidad(self):
        print(f"Nivel de Especialidad Clase Ingeniero {self.esp}")

p1 = Persona(3)
p1.Mensaje()
p1.NivelEspecialidad()

p2=Obrero(7)
p2.Mensaje()
p2.NivelEspecialidad()

p3=Ingeniero(8)
p3.Mensaje()
p3.NivelEspecialidad()



#METODOS MAGICOS
#1
class Tiempo:
    def __init__(self, h=0, m=0, s=0):
        self.hora = h
        self.minuto = m
        self.segundos = s

    def Imprimir(self):
        return f"Tiempo: {self.hora}:{self.minuto}:{self.segundos}"

e=Tiempo(12,25,20)
print(e.Imprimir())
print(e.hora,":",e.minuto,":",e.segundos)


#2
#METODO MAGICO __ADD __SUB
class Time:
    def __init__(self, h=0, m=0, s=0):
        self.h = h
        self.m = m
        self.s = s

    def __add__(self, other):
        h = self.h + other.h
        m = self.m + other.m
        s = self.s + other.s
        print(f"Time({h}, {m}, {s})")

    def __sub__(self, other):
        h = self.h - other.h
        m = self.m - other.m
        s = self.s - other.s
        print(f"Time({h}, {m}, {s})")

a=Time(2,16,48)
b=Time(3,51,22)
print(a+b)
print(a-b)