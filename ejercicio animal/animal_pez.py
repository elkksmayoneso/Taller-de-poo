from clase_animal import Animal

class Pez(Animal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color,
                 tipo_agua, velocidad_nado):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.tipo_agua = tipo_agua
        self.velocidad_nado = velocidad_nado

    def nadar(self):
        print(f"{self.nombre} está nadando.")

    def formar_cardumen(self):
        print(f"{self.nombre} se está agrupando en cardumen.")
