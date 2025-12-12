from src.storage.json_storage import cargar_inventario
from src.ui.menu import ejecutar_menu


def main():
    inventario = cargar_inventario()
    ejecutar_menu(inventario, "src/data/inventario.json")


if __name__ == "__main__":
    main()
