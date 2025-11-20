from clase_animal import Animal

class Mamifero(Animal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color,
                 pelaje, tipo_parto):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.pelaje = pelaje
        self.tipo_parto = tipo_parto

    def amamantar(self):
        print(f"{self.nombre} está amamantando a sus crías.")

    def regular_temperatura(self):
        print(f"{self.nombre} está regulando su temperatura corporal.")
