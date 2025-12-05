class Figura:
    def area(self):
        pass

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.14159 * self.radio ** 2

class Rectangulo(Figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto
#encapsulacion ligera

class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def get_tipo(self):
        return "Persona"

class Estudiante(Persona):
    def get_tipo(self):
        return "Estudiante"

class Profesor(Persona):
    def get_tipo(self):
        return "Profesor"


personas = [
    Persona("Luis"),
    Estudiante("Ana"),
    Profesor("Carlos")
]

for p in personas:
    print(p.nombre, "-", p.get_tipo())

#sov¿bre escritura total

class Empleado:
    def calcular_pago(self):
        return 0

class EmpleadoHoras(Empleado):
    def __init__(self, horas, valor_hora):
        self.horas = horas
        self.valor_hora = valor_hora

    def calcular_pago(self):
        return self.horas * self.valor_hora

class EmpleadoFijo(Empleado):
    def __init__(self, salario):
        self.salario = salario

    def calcular_pago(self):
        return self.salario

empleados = [
    EmpleadoHoras(40, 15000),
    EmpleadoFijo(2000000)
]

for e in empleados:
    print("Pago:", e.calcular_pago())
