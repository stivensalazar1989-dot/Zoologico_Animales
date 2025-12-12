from .animal import Animal


class Acuatico(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, tipo_agua, profundidad_necesaria, es_agua_salada):
        super().__init__(nombre, especie, edad, peso_kg)
        self.tipo_agua = tipo_agua
        self.profundidad_necesaria = profundidad_necesaria
        self.es_agua_salada = es_agua_salada

    def tipo_alimentacion(self):
        return "insectivoro"

    def calcular_costo_mantenimiento_diario(self):
        base = 12
        profundidad_factor = 0.25 * self.profundidad_necesaria
        agua_salada_extra = 5 if self.es_agua_salada else 0
        return base + profundidad_factor + agua_salada_extra
