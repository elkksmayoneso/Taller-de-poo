from clase_animal import Animal

class Insecto(Animal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color,
                 alas, antenas):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.alas = alas
        self.antenas = antenas

    def volar(self):
        print(f"{self.nombre} está volando.")

    def metamorfosis(self):
        print(f"{self.nombre} está en proceso de metamorfosis.")
