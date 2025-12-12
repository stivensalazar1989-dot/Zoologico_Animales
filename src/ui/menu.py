from src.ui.vista_consola import limpiar, titulo
from src.models.mamifero import Mamifero
from src.models.ave import Ave
from src.models.reptil import Reptil
from src.models.acuatico import Acuatico
from src.services.zoologico_service import ZoologicoService
from src.storage.json_storage import guardar_inventario

servicio = ZoologicoService()


def ejecutar_menu(inventario, ruta):
    while True:
        limpiar()
        titulo("Zoológico - Menú principal")

        print("1. Agregar animal")
        print("2. Listar animales")
        print("3. Buscar animal")
        print("4. Eliminar animal")
        print("5. Guardar y salir")

        opcion = input("\nSeleccione una opción: ").lower().strip()

        if opcion == "1":
            agregar_animal(inventario)

        elif opcion == "2":
            listar_animales(inventario)

        elif opcion == "3":
            buscar_animales(inventario)

        elif opcion == "4":
            eliminar_animal(inventario)

        elif opcion == "5":
            guardar_inventario(inventario)
            print("Inventario guardado. ¡Hasta luego!")
            break

        else:
            input("Opción inválida. Enter para continuar.").lower().strip()


def agregar_animal(inventario):
    limpiar()
    titulo("Agregar animal")

    print("1. Mamífero")
    print("2. Ave")
    print("3. Reptil")
    print("4. Acuático")

    tipo = input("Seleccione tipo: ").lower().strip()

    nombre = input("Nombre: ").lower().strip()
    especie = input("Especie: ").lower().strip()
    edad = int(input("Edad: "))
    peso = float(input("Peso KG: "))

    if tipo == "1":
        pelaje = input("Tipo pelaje: ").lower().strip()
        nocturno = input("¿Es nocturno? (s/n): ").lower().strip() == "s"
        temp = float(input("Temperatura corporal: "))
        animal = Mamifero(nombre, especie, edad, peso, pelaje, nocturno, temp)

    elif tipo == "2":
        alas = float(input("Envergadura alas: "))
        volar = input("¿Puede volar? (s/n): ").lower().strip() == "s"
        pico = input("Tipo pico: ").strip().lower()
        animal = Ave(nombre, especie, edad, peso, alas, volar, pico)

    elif tipo == "3":
        escamas = input("Tipo escamas: ").strip().lower()
        venenoso = input("¿Es venenoso? (s/n): ").lower().strip() == "s"
        temp_pref = float(input("Temperatura preferida: "))
        animal = Reptil(nombre, especie, edad, peso, escamas, venenoso, temp_pref)

    elif tipo == "4":
        agua = input("Tipo de agua (dulce/salada): ").strip().lower()
        profundidad = float(input("Profundidad necesaria: "))
        salada = input("¿Es agua salada? (s/n): ").lower().strip() == "s"
        animal = Acuatico(nombre, especie, edad, peso, agua, profundidad, salada)

    else:
        input("Tipo inválido. Enter...").lower().strip()
        return

    servicio.agregar(inventario, animal)
    input("Animal agregado. Enter...").lower().strip()


def listar_animales(inventario):
    limpiar()
    titulo("Listado de animales")

    if not inventario:
        input("No hay animales. Enter...").strip().lower()
        return

    for i, a in enumerate(inventario):
        print(f"{i}. {a.nombre} ({type(a).__name__}) - {a.especie}")

    input("\nEnter para continuar...").strip().lower()


def buscar_animales(inventario):
    limpiar()
    titulo("Buscar animal")

    texto = input("Ingrese nombre o parte del nombre: ").strip().lower()
    resultados = servicio.buscar(inventario, texto)

    if not resultados:
        input("No se encontraron animales. Enter...").lower().strip()
        return

    for i, a in resultados:
        print(f"{i}. {a.nombre} ({type(a).__name__})")

    input("\nEnter para continuar...").lower().strip()


def eliminar_animal(inventario):
    listar_animales(inventario)

    try:
        index = int(input("\nIngrese índice a eliminar: "))
        servicio.eliminar(inventario, index)
        input("Eliminado. Enter...")
    except:
        input("Índice inválido. Enter...").lower().strip()
