from clase_animal import Animal

class Ave(Animal):
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color,
                 envergadura, canto):
        super().__init__(nombre, edad, habitat, dieta, tamaño, color)
        self.envergadura = envergadura
        self.canto = canto

    def volar(self):
        print(f"{self.nombre} está volando a gran altura.")

    def poner_huevo(self):
        print(f"{self.nombre} está poniendo un huevo.")
