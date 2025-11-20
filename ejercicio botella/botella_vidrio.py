from clase_botella import Botella

class BotellaVidrio(Botella):
    def __init__(self,material, capacidad, forma, diseño, tapa, grabados,fragil):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.fragil = fragil
    def reutilizacion(self):
        return "La botella de vidrio puede reutilizarse múltiples veces sin deterioro."

    def transparencia(self):
        return "La botella de vidrio es totalmente transparente, permitiendo ver su contenido."
