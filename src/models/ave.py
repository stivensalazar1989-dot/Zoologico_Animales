from .animal import Animal


class Ave(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, envergadura_alas, puede_volar, tipo_pico):
        super().__init__(nombre, especie, edad, peso_kg)
        self.envergadura_alas = envergadura_alas
        self.puede_volar = puede_volar
        self.tipo_pico = tipo_pico

    def tipo_alimentacion(self):
        return "herbivoro"

    def calcular_costo_mantenimiento_diario(self):
        base = 10
        vuelo_extra = 3 if self.puede_volar else 0
        return base + vuelo_extra + (0.2 * self.peso_kg)
