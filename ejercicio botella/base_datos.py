class Base_datos:
    def __init__(self):
        self.lista_botella =[]
    
    def agregar_botella(self, dato_botella):
        self.lista_botella.append(dato_botella)
    
    def extender_lista(self, dato_agregado):
        self.lista_botella.extend(dato_agregado)
    
    def eliminar_dato_lista(self, dato_posicion):
        self.lista_botella.pop(dato_posicion)
    
    def insertar_dato_lista(self, dato, posicion,):
        self.lista_botella.insert(dato, posicion)
    
    def eliminar_dato(self, dato):
        self.lista_botella.remove(dato)
    
    def posicion_dato(self,dato):
        self.lista_botella.index(dato)
        
    def contar_dato(self, dato):
        self.lista_botella.count(dato)
    
    def ordenar_lista(self):
        self.lista_botella.sort()
    
    def invertir_orden(self):
        self.lista_botella.reverse()
    
    def imprimir_datos(self):
        if not self.lista_botella:
            print("No hay botellas registradas.")
            return

        print("\n===== LISTA DE BOTELLAS =====")
        for botella in self.lista_botella:
            print("Lista botella de",botella.material)
            print("Material:", botella.material)
            print("Capacidad:", botella.capacidad)
            print("Forma:", botella.forma)
            print("Diseño:", botella.diseño)
            print("Tapa:", botella.tapa)
            print("Grabados:", botella.grabados)
            print("-" * 40)
            
        
