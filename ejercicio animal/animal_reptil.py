from clase_animal import Animal

class Reptil(Animal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color,
                 tipo_escamas, veneno):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.tipo_escamas = tipo_escamas
        self.veneno = veneno

    def tomar_sol(self):
        print(f"{self.nombre} está tomando el sol para calentarse.")

    def mudar_piel(self):
        print(f"{self.nombre} está mudando su piel.")
