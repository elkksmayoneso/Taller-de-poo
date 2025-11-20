from clase_carro import Carro

class CarroCarga(Carro):
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible,
                 capacidad_carga, tipo_compartimento):
        super().__init__(modelo, color, motor, puertas, capacidad, combustible)
        self.capacidad_carga = capacidad_carga
        self.tipo_compartimento = tipo_compartimento

    def cargar(self):
        print("El compartimento de carga está siendo cargado.")

    def descargar(self):
        print("La carga está siendo descargada.")
