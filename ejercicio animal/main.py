from animal_mamifero import Mamifero
from animal_reptil import Reptil
from animal_pez import Pez
from animal_insecto import Insecto
from animal_ave import Ave
from base_datos import Base_datos

def menu():
    print("\n======= MENÚ BASE DE DATOS DE ANIMALES =======")
    print("1. Agregar Mamífero")
    print("2. Agregar Reptil")
    print("3. Agregar Pez")
    print("4. Agregar Insecto")
    print("5. Agregar Ave")
    print("6. Mostrar todos los animales")
    print("7. Eliminar animal por posición")
    print("8. Eliminar animal por nombre")
    print("9. Insertar animal en posición específica")
    print("10. Ordenar lista por nombre")
    print("11. Invertir lista")
    print("12. Contar animales por nombre")
    print("13. Salir")
    print("==============================================")

bd = Base_datos()

def pedir_atributos_generales():
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    habitat = input("Hábitat: ")
    dieta = input("Dieta: ")
    tamaño = input("Tamaño: ")
    color = input("Color: ")
    return nombre, edad, habitat, dieta, tamaño, color

while True:
    menu()
    op = int(input("Seleccione una opción: "))

    match op:
        case 1:
            print("\n--- Agregar Mamífero ---")
            nombre, edad, habitat, dieta, tamaño, color = pedir_atributos_generales()
            pelaje = input("Tipo de pelaje: ")
            tipo_parto = input("Tipo de parto: ")

            animal = Mamifero(nombre, edad, habitat, dieta, tamaño, color, pelaje, tipo_parto)
            bd.agregar(animal)
            print("Mamífero agregado correctamente.")

        case 2:
            print("\n--- Agregar Reptil ---")
            nombre, edad, habitat, dieta, tamaño, color = pedir_atributos_generales()
            escamas = input("Tipo de escamas: ")
            veneno = input("¿Tiene veneno? (Sí/No): ")

            animal = Reptil(nombre, edad, habitat, dieta, tamaño, color, escamas, veneno)
            bd.agregar(animal)
            print("Reptil agregado correctamente.")

        case 3:
            print("\n--- Agregar Pez ---")
            nombre, edad, habitat, dieta, tamaño, color = pedir_atributos_generales()
            agua = input("Tipo de agua (dulce/salada): ")
            velocidad = input("Velocidad de nado: ")

            animal = Pez(nombre, edad, habitat, dieta, tamaño, color, agua, velocidad)
            bd.agregar(animal)
            print("Pez agregado correctamente.")

        case 4:
            print("\n--- Agregar Insecto ---")
            nombre, edad, habitat, dieta, tamaño, color = pedir_atributos_generales()
            alas = input("¿Tiene alas? (Sí/No): ")
            antenas = input("Cantidad de antenas: ")

            animal = Insecto(nombre, edad, habitat, dieta, tamaño, color, alas, antenas)
            bd.agregar(animal)
            print("Insecto agregado correctamente.")

        case 5:
            print("\n--- Agregar Ave ---")
            nombre, edad, habitat, dieta, tamaño, color = pedir_atributos_generales()
            envergadura = input("Envergadura (cm): ")
            canto = input("Tipo de canto: ")

            animal = Ave(nombre, edad, habitat, dieta, tamaño, color, envergadura, canto)
            bd.agregar(animal)
            print("Ave agregada correctamente.")

        case 6:
            bd.imprimir()

        case 7:
            pos = int(input("Posición a eliminar (1 en adelante): ")) - 1
            try:
                bd.eliminar_por_posicion(pos)
                print("Animal eliminado correctamente.")
            except:
                print("Posición inválida.")

        case 8:
            nombre = input("Nombre del animal a eliminar: ")
            for animal in bd.lista_animales:
                if animal.nombre.lower() == nombre.lower():
                    bd.eliminar_animal(animal)
                    print("Animal eliminado correctamente.")
                    break
            else:
                print("No se encontró un animal con ese nombre.")

        case 9:
            print("\n--- Insertar animal ---")
            pos = int(input("Posición donde insertar (1 en adelante): ")) - 1
            nombre, edad, habitat, dieta, tamaño, color = pedir_atributos_generales()

            print("¿Qué tipo de animal desea insertar?")
            print("1. Mamífero")
            print("2. Reptil")
            print("3. Pez")
            print("4. Insecto")
            print("5. Ave")
            tipo = int(input("Seleccione: "))

            match tipo:
                case 1:
                    pelaje = input("Tipo de pelaje: ")
                    parto = input("Tipo de parto: ")
                    animal = Mamifero(nombre, edad, habitat, dieta, tamaño, color, pelaje, parto)

                case 2:
                    escamas = input("Tipo de escamas: ")
                    veneno = input("¿Tiene veneno?: ")
                    animal = Reptil(nombre, edad, habitat, dieta, tamaño, color, escamas, veneno)

                case 3:
                    agua = input("Tipo de agua: ")
                    velocidad = input("Velocidad de nado: ")
                    animal = Pez(nombre, edad, habitat, dieta, tamaño, color, agua, velocidad)

                case 4:
                    alas = input("¿Tiene alas?: ")
                    antenas = input("Cantidad de antenas: ")
                    animal = Insecto(nombre, edad, habitat, dieta, tamaño, color, alas, antenas)

                case 5:
                    envergadura = input("Envergadura: ")
                    canto = input("Tipo de canto: ")
                    animal = Ave(nombre, edad, habitat, dieta, tamaño, color, envergadura, canto)

            bd.insertar(pos, animal)
            print("Animal insertado correctamente.")

        case 10:
            bd.ordenar()
            print("Lista ordenada por nombre.")

        case 11:
            bd.invertir()
            print("Lista invertida.")

        case 12:
            nombre = input("Nombre a contar: ")
            total = sum(1 for a in bd.lista_animales if a.nombre.lower() == nombre.lower())
            print(f"Hay {total} animales con el nombre '{nombre}'.")

        case 13:
            print("Saliendo del programa...")
            break

        case _:
            print("Opción inválida, intente de nuevo.")
