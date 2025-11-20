class Botella:
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseño = diseño
        self.tapa = tapa
        self.grabados = grabados

    def contener_liquidos(self):
        return f"La botella de {self.material} contiene líquidos de forma segura."

    def facilitar_vertido(self):
        return "La botella permite verter el líquido de manera controlada."

    def cierre_hermetico(self):
        return "La tapa proporciona un cierre hermético para evitar fugas."

    def transporte(self):
        return "La botella puede transportarse fácilmente gracias a su forma ergonómica."

