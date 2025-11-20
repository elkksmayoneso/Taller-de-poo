from clase_carro import Carro

class CarroPasajeros(Carro):
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible,
                 tipo_servicio, maletero):
        super().__init__(modelo, color, motor, puertas, capacidad, combustible)
        self.tipo_servicio = tipo_servicio
        self.maletero = maletero

    def anunciar_parada(self):
        print("Próxima parada…")

    def abrir_puerta_trasera(self):
        print("La puerta trasera para pasajeros se ha abierto.")