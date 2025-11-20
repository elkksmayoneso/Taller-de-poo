from clase_carro import Carro

class CarroDeportivo(Carro):
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible,
                 turbo, velocidad_max):
        super().__init__(modelo, color, motor, puertas, capacidad, combustible)
        self.turbo = turbo
        self.velocidad_max = velocidad_max

    def activar_turbo(self):
        print(f"Turbo activado en el {self.modelo}.")

    def modo_deportivo(self):
        print("El carro ha entrado en modo deportivo.")