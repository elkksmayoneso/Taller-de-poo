from carro_deportivo import CarroDeportivo
from carro_pasajeros import CarroPasajeros
from carro_carga import CarroCarga
from base_datos import Base_datos

def menu():
    print("\n===== MENÚ BASE DE DATOS DE CARROS =====")
    print("1. Agregar carro deportivo")
    print("2. Agregar carro de pasajeros")
    print("3. Agregar carro de carga")
    print("4. Mostrar todos los carros")
    print("5. Eliminar carro por posición")
    print("6. Insertar carro en posición específica")
    print("7. Contar carros por modelo")
    print("8. Salir")
    print("=========================================")

bd = Base_datos()

while True:
    menu()
    op = int(input("Seleccione: "))

    match op:
        case 1:
            print("\n--- Carro Deportivo ---")
            modelo = input("Modelo: ")
            color = input("Color: ")
            motor = input("Motor: ")
            puertas = input("Número de puertas: ")
            capacidad = input("Capacidad pasajeros: ")
            combustible = input("Tipo de combustible: ")
            turbo = input("¿Tiene turbo? (Sí/No): ")
            vmax = input("Velocidad máxima: ")

            carro = CarroDeportivo(modelo, color, motor, puertas, capacidad, combustible, turbo, vmax)
            bd.agregar_carro(carro)
            print("Carro deportivo agregado.")

        case 2:
            print("\n--- Carro de Pasajeros ---")
            modelo = input("Modelo: ")
            color = input("Color: ")
            motor = input("Motor: ")
            puertas = input("Número de puertas: ")
            capacidad = input("Capacidad pasajeros: ")
            combustible = input("Tipo de combustible: ")
            servicio = input("Tipo de servicio: ")
            maletero = input("Tamaño del maletero: ")

            carro = CarroPasajeros(modelo, color, motor, puertas, capacidad, combustible, servicio, maletero)
            bd.agregar_carro(carro)
            print("Carro de pasajeros agregado.")

        case 3:
            print("\n--- Carro de Carga ---")
            modelo = input("Modelo: ")
            color = input("Color: ")
            motor = input("Motor: ")
            puertas = input("Número de puertas: ")
            capacidad = input("Capacidad pasajeros: ")
            combustible = input("Tipo de combustible: ")
            carga = input("Capacidad de carga: ")
            compartimento = input("Tipo de compartimento: ")

            carro = CarroCarga(modelo, color, motor, puertas, capacidad, combustible, carga, compartimento)
            bd.agregar_carro(carro)
            print("Carro de carga agregado.")

        case 4:
            bd.imprimir()

        case 5:
            pos = int(input("Posición a eliminar (1 en adelante): ")) - 1
            bd.eliminar_por_posicion(pos)
            print("Carro eliminado.")

        case 6:
            pos = int(input("Posición donde insertar (1 en adelante): ")) - 1
            modelo = input("Modelo: ")
            color = input("Color: ")
            motor = input("Motor: ")
            puertas = input("Puertas: ")
            capacidad = input("Capacidad pasajeros: ")
            combustible = input("Combustible: ")
            carro = Carro(modelo, color, motor, puertas, capacidad, combustible)
            bd.insertar_carro(pos, carro)
            print("Carro insertado.")

        case 7:
            modelo = input("Modelo a contar: ")
            total = sum(1 for c in bd.lista_carros if c.modelo.lower() == modelo.lower())
            print(f"Hay {total} carros modelo {modelo}.")

        case 8:
            print("Saliendo...")
            break

