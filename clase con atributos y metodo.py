class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
class CuentaBanco:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def obtener_saldo(self):
        return self.saldo

    def esta_activa(self):
        return self.saldo > 0

    def calcular_interes(self, tasa):
        return self.saldo * (tasa / 100)

class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def calcular_area(self):
        return self.ancho * self.alto

    def calcular_perimetro(self):
        return 2 * (self.ancho + self.alto)

    def es_cuadrado(self):
        return self.ancho == self.alto

    def comparar_con(self, otro_rectangulo):
        area1 = self.calcular_area()
        area2 = otro_rectangulo.calcular_area()

        if area1 > area2:
            return "Este rectángulo es mayor"
        elif area1 < area2:
            return "El otro rectángulo es mayor"
        else:
            return "Ambos tienen la misma área"

