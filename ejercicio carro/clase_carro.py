class Carro:
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.puertas = puertas
        self.capacidad = capacidad
        self.combustible = combustible

    def arrancar(self):
        print(f"El carro {self.modelo} ha arrancado.")

    def apagar(self):
        print(f"El carro {self.modelo} ha sido apagado.")

    def acelerar(self):
        print(f"El carro {self.modelo} está acelerando.")

    def frenar(self):
        print(f"El carro {self.modelo} está frenando.")

    def encender_luces(self):
        print("Las luces están encendidas.")

    def girar_direccion(self):
        print("El sistema de dirección está funcionando.")

    def abrir_ventanas(self):
        print("Las ventanas se han abierto.")

    