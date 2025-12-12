class ZoologicoService:

    def agregar(self, inventario, animal):
        inventario.append(animal)

    def eliminar(self, inventario, index):
        if 0 <= index < len(inventario):
            inventario.pop(index)

    def listar(self, inventario):
        return inventario

    def buscar(self, inventario, texto):
        texto = texto.lower()
        return [(i, a) for i, a in enumerate(inventario) if texto in a.nombre.lower()]
