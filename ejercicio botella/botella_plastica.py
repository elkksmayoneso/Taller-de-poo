from clase_botella import Botella

class BotellaPlastico(Botella):
    def __init__(self,material, capacidad, forma, diseño, tapa, grabados,maleable):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.maleable = maleable
    def manejo(self):
        return "La botella de plástico es liviana y fácil de manejar."

    def compatibilidad_bebidas(self):
        return "Compatible con bebidas frías."

