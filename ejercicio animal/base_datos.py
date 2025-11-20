class Base_datos:
    def __init__(self):
        self.lista_animales = []

    def agregar(self, animal):
        self.lista_animales.append(animal)

    def extender(self, lista):
        self.lista_animales.extend(lista)

    def eliminar_por_posicion(self, pos):
        self.lista_animales.pop(pos)

    def eliminar_animal(self, animal):
        self.lista_animales.remove(animal)

    def insertar(self, pos, animal):
        self.lista_animales.insert(pos, animal)

    def ordenar(self):
        self.lista_animales.sort(key=lambda a: a.nombre)

    def invertir(self):
        self.lista_animales.reverse()

    def imprimir(self):
        if not self.lista_animales:
            print("No hay animales registrados.")
            return

        print("\n====== LISTA DE ANIMALES ======")
        for a in self.lista_animales:
            print(f"Nombre: {a.nombre}")
            print(f"Edad: {a.edad}")
            print(f"Hábitat: {a.habitat}")
            print(f"Dieta: {a.dieta}")
            print(f"Tamaño: {a.tamaño}")
            print(f"Color: {a.color}")
            print("-" * 40)
