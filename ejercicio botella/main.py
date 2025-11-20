from botella_plastica import BotellaPlastico
from botella_vidrio import BotellaVidrio
from base_datos import Base_datos

def menu():
    print("\n===== MENÚ BASE DE DATOS DE BOTELLAS =====")
    print("1. Agregar botella de plástico")
    print("2. Agregar botella de vidrio")
    print("3. Mostrar todas las botellas")
    print("4. Eliminar botella por posición")
    print("5. Eliminar botella por dato")
    print("6. Insertar botella en posición específica")
    print("7. Extender lista con varias botellas (múltiples)")
    print("8. Contar cuántas botellas hay de un material")
    print("9. Ver posición (índice) de una botella por material")
    print("10. Ordenar lista por material")
    print("11. Invertir orden de la lista")
    print("12. Salir")
    print("==========================================")


obj_base_datos = Base_datos()
    
while True:
    menu()
    opcion=int(input("Seleccione una opcion: "))
    match opcion:
        case 1: 
            print("Botella de plástico")
            material = "plastico"
            capacidad = input("Capacidad: ")
            forma = input("Forma: ")
            diseño = input("Diseño: ")
            tapa = input("Tapa: ")
            grabados = input("Grabados: ")
            maleable = input("¿Es maleable? (Si/No): ")

            botella = BotellaPlastico(material, capacidad, forma, diseño, tapa, grabados, maleable)
            obj_base_datos.agregar_botella(botella)
            print("Botella de plástico agregada correctamente.")
        case 2:
            print("Botella de vidrio")
            material = "vidrio"
            capacidad = input("Capacidad: ")
            forma = input("Forma: ")
            diseño = input("Diseño: ")
            tapa = input("Tapa: ")
            grabados = input("Grabados: ")
            fragil = input("¿Es fragil? (Si/No): ")

            botella = BotellaVidrio(material, capacidad, forma, diseño, tapa, grabados, fragil)
            obj_base_datos.agregar_botella(botella)
            print("Botella de vidrio agregada correctamente.")
        case 3:
            obj_base_datos.imprimir_datos()
        case 4:
            pos = int(input("Posición a eliminar: ")) -1
            if 0 <= pos <= len(obj_base_datos.lista_botella):
                obj_base_datos.eliminar_dato_lista
                print("Botella eliminada correctamente")
            else:
                print ("Posición invalida")
        case 5:
            material = input("Material de la botella que desea eliminar: ")
            for botella in obj_base_datos.lista_botella:
                if botella.material.lower() == material.lower():
                    obj_base_datos.eliminar_dato(botella)
                    print("Botella eliminada.")
                    break
            else:
                print("No se encontró una botella con ese material.")
        case 6:
            material = input("Material (Plástico/Vidrio): ")
            capacidad = input("Capacidad: ")
            forma = input("Forma: ")
            diseño = input("Diseño: ")
            tapa = input("Tapa: ")
            grabados = input("Grabados: ")

            if material.lower() == "plástico":
                extra = input("¿Es maleable? Si/No: ")
                botella = BotellaPlastico(material, capacidad, forma, diseño, tapa, grabados, extra)
            else:
                extra = input("¿Es frágil? Si/No: ")
                botella = BotellaVidrio(material, capacidad, forma, diseño, tapa, grabados, extra)

            posicion = int(input("Posición donde insertar (inicia en 1): ")) - 1
            obj_base_datos.insertar_dato_lista(posicion, botella)
            print("Botella insertada.")
        case 7:
            print("Se agregarán 2 botellas de ejemplo a la lista (solo prueba).")
            botella1 = BotellaPlastico("Plástico", "500ml", "Ovalada", "Liso", "Rosca", "Ninguno", "Sí")
            botella2 = BotellaVidrio("Vidrio", "750ml", "Redonda", "Transparente", "Corcho", "Ninguno", "Sí")
            obj_base_datos.extender_lista([botella1, botella2])
            print("Lista extendida correctamente.")
        case 8:
            material = input("Material a contar: ")
            total = sum(1 for b in obj_base_datos.lista_botella if b.material.lower() == material.lower())
            print(f"Hay {total} botellas de {material}.")
        case 9:
            material = input("Material a buscar: ")
            for i, botella in enumerate(obj_base_datos.lista_botella):
                if botella.material.lower() == material.lower():
                    print(f"La primera botella de {material} está en la posición {i+1}.")
                    break
            else:
                print("No se encontró ninguna botella con ese material.")
        case 10:
            obj_base_datos.lista_botella.sort(key=lambda b: b.material)
            print("Lista ordenada por material.")
        case 11:
            obj_base_datos.invertir_orden()
            print("Orden invertido.")
        case 12:
            print("Saliendo del programa...")
            break