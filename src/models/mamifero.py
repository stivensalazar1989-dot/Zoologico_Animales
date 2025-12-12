from .animal import Animal


class Mamifero(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, tipo_pelaje, es_nocturno, temperatura_corporal):
        super().__init__(nombre, especie, edad, peso_kg)
        self.tipo_pelaje = tipo_pelaje
        self.es_nocturno = es_nocturno
        self.temperatura_corporal = temperatura_corporal

    def tipo_alimentacion(self):
        return "omnivoro"

    def calcular_costo_mantenimiento_diario(self):
        base = 15
        peso_factor = 0.3 * self.peso_kg
        nocturno_extra = 5 if self.es_nocturno else 0
        return base + peso_factor + nocturno_extra
