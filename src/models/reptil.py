from .animal import Animal


class Reptil(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, tipo_escamas, es_venenoso, temperatura_preferida):
        super().__init__(nombre, especie, edad, peso_kg)
        self.tipo_escamas = tipo_escamas
        self.es_venenoso = es_venenoso
        self.temperatura_preferida = temperatura_preferida

    def tipo_alimentacion(self):
        return "carnivoro"

    def calcular_costo_mantenimiento_diario(self):
        base = 8
        veneno_extra = 7 if self.es_venenoso else 0
        temp_factor = 0.1 * self.temperatura_preferida
        return base + veneno_extra + temp_factor
