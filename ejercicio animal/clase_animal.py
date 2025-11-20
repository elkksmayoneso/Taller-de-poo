class Animal:
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    def moverse(self):
        print(f"{self.nombre} se está moviendo.")

    def comunicarse(self):
        print(f"{self.nombre} se está comunicando.")

    def reproducirse(self):
        print(f"{self.nombre} está en proceso de reproducción.")

    def alimentarse(self):
        print(f"{self.nombre} se está alimentando.")

    def adaptarse(self):
        print(f"{self.nombre} se está adaptando a su entorno.")

    def instintos(self):
        print(f"{self.nombre} está actuando por instinto.")

    def descansar(self):
        print(f"{self.nombre} está descansando.")

    def dormir(self):
        print(f"{self.nombre} está durmiendo.")

    def interaccion_social(self):
        print(f"{self.nombre} está interactuando socialmente.")
