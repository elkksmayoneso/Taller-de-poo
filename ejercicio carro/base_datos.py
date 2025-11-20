class Base_datos:
    def __init__(self):
        self.lista_carros = []

    def agregar_carro(self, carro):
        self.lista_carros.append(carro)

    def extender_lista(self, lista):
        self.lista_carros.extend(lista)

    def eliminar_por_posicion(self, pos):
        self.lista_carros.pop(pos)

    def eliminar_carro(self, carro):
        self.lista_carros.remove(carro)

    def insertar_carro(self, pos, carro):
        self.lista_carros.insert(pos, carro)

    def ordenar(self):
        self.lista_carros.sort(key=lambda c: c.modelo)

    def invertir(self):
        self.lista_carros.reverse()

    def imprimir(self):
        if not self.lista_carros:
            print("No hay carros registrados.")
            return

        print("\n====== LISTA DE CARROS ======")
        for c in self.lista_carros:
            print(f"Modelo: {c.modelo}")
            print(f"Color: {c.color}")
            print(f"Motor: {c.motor}")
            print(f"Puertas: {c.puertas}")
            print(f"Capacidad: {c.capacidad}")
            print(f"Combustible: {c.combustible}")
            print("-" * 40)
