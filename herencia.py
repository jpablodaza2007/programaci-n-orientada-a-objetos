class Animal:
    pass

class Perro(Animal):
    pass

class Gato(Animal):
    pass

perro = Perro()
gato = Gato()

print(isinstance(perro, Perro))  
print(isinstance(perro, Animal))
print(isinstance(perro, Gato))
print(isinstance(gato, Gato))
print(isinstance(gato, Animal))
print(isinstance(gato, Perro))

class Vehiculo:
    """Nivel 1: Base más general"""
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.encendido = False

    def encender(self):
        self.encendido = True
        print(f"{self.marca} {self.modelo} encendido")

    def apagar(self):
        self.encendido = False
        print(f"{self.marca} {self.modelo} apagado")


class VehiculoTerrestre(Vehiculo):
    """Nivel 2: Especialización media"""
    def __init__(self, marca, modelo, num_ruedas):
        super().__init__(marca, modelo)
        self.num_ruedas = num_ruedas

    def frenar(self):
        print(f"Frenando con {self.num_ruedas} ruedas")


class Automovil(VehiculoTerrestre):
    """Nivel 3: Especialización alta"""
    pass
